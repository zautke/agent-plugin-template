#!/usr/bin/env python3
"""Conformance checker for the agent-plugin-template.

Validates:
  1. plugin.json against docs/schemas/plugin.schema.json (official Agent Plugins 1.0.0 schema)
  2. mcp.json against docs/schemas/mcp.schema.json (official Agent Plugins 1.0.0 schema)
  3. Spec-level rules JSON Schema can't express:
     - plugin-relative paths start with ./ and stay in the root
     - plugin.json and mcp.json $schema versions match
     - skill directories: SKILL.md present, frontmatter parses, name == dir name,
       name matches ^[a-z0-9](-?[a-z0-9])*$-ish per Agent Skills spec
  4. .mcp.json (Claude Code compat, OPTIONAL — absent in this repo) declares the same
     server names as mcp.json; skipped when absent
  5. Compat manifests parse as JSON

Exits non-zero on any failure. Uses jsonschema when importable, else a
minimal hand-rolled check (still checks required fields and additionalProperties).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
failures = []

def ok(msg): print(f"  PASS  {msg}")
def fail(msg):
    failures.append(msg)
    print(f"  FAIL  {msg}")

def load_json(rel):
    p = ROOT / rel
    try:
        return json.loads(p.read_text())
    except Exception as e:
        fail(f"{rel}: invalid JSON ({e})")
        return None

def validate_with_schema(doc, schema_path, label):
    try:
        import jsonschema
        schema = json.loads(Path(schema_path).read_text())
        jsonschema.validate(doc, schema)
        ok(f"{label} conforms to {Path(schema_path).name}")
        return
    except ImportError:
        pass
    except Exception as e:
        fail(f"{label}: schema violation: {e}")
        return
    # Minimal fallback
    schema = json.loads(Path(schema_path).read_text())
    for req in schema.get("required", []):
        if req not in doc:
            fail(f"{label}: missing required field {req!r}")
    extra = set(doc) - set(schema.get("properties", {}))
    if schema.get("additionalProperties") is False and extra:
        fail(f"{label}: unexpected fields {sorted(extra)}")
    if not any(f.startswith(label) for f in failures):
        ok(f"{label}: basic checks passed (jsonschema not installed)")

print("== Manifests against vendored official schemas ==")
plugin = load_json("plugin.json")
mcp = load_json("mcp.json")
if plugin is not None:
    validate_with_schema(plugin, ROOT / "docs/schemas/plugin.schema.json", "plugin.json")
if mcp is not None:
    validate_with_schema(mcp, ROOT / "docs/schemas/mcp.schema.json", "mcp.json")

print("== Spec-level checks ==")
if plugin and mcp:
    pv = plugin.get("$schema", "")
    mv = mcp.get("$schema", "")
    if pv.rsplit("/", 2)[-2] == mv.rsplit("/", 2)[-2]:
        ok("plugin.json and mcp.json target the same spec version")
    else:
        fail(f"$schema version mismatch: {pv} vs {mv}")

name = (plugin or {}).get("name", "")
if re.fullmatch(r"(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", name or "") and 1 <= len(name) <= 64:
    ok(f"name {name!r} matches naming constraints")
else:
    fail(f"name {name!r} violates Agent Plugins naming constraints")

for server, cfg in (mcp or {}).get("mcpServers", {}).items():
    cmd = cfg.get("command", "")
    if cfg.get("type") == "stdio" and cmd.startswith("./"):
        target = (ROOT / cmd).resolve()
        try:
            target.relative_to(ROOT.resolve())
            ok(f"server {server}: command {cmd} resolves inside plugin root")
        except ValueError:
            fail(f"server {server}: command escapes plugin root: {cmd}")
        if not target.exists():
            fail(f"server {server}: command not found: {cmd}")
    cwd = cfg.get("cwd", "")
    if cwd and not (cwd.startswith("./") or cwd == "${PLUGIN_ROOT}" or cwd.startswith("${PLUGIN_ROOT}/")
                    or cwd == "${PLUGIN_DATA}" or cwd.startswith("${PLUGIN_DATA}/")):
        fail(f"server {server}: cwd {cwd!r} is not an allowed form")

print("== Example skills (docs/examples) ==")
skill_re = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
skills_dir = ROOT / "docs" / "examples"
found = False
for d in sorted(skills_dir.iterdir()) if skills_dir.is_dir() else []:
    if not d.is_dir():
        continue
    found = True
    sk = d / "SKILL.md"
    if not sk.is_file():
        fail(f"docs/examples/{d.name}: missing SKILL.md")
        continue
    text = sk.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail(f"docs/examples/{d.name}/SKILL.md: missing frontmatter block")
        continue
    fm = m.group(1)
    fm_name = re.search(r"^name:\s*(\S.*)$", fm, re.M)
    fm_desc = re.search(r"^description:\s*(\S.*)$", fm, re.M)
    if not fm_name or fm_name.group(1).strip() != d.name:
        fail(f"docs/examples/{d.name}/SKILL.md: frontmatter name != directory name")
    elif not skill_re.fullmatch(d.name) or "--" in d.name:
        fail(f"docs/examples/{d.name}: invalid skill name")
    else:
        ok(f"docs/examples/{d.name}: name ok")
    if not fm_desc:
        fail(f"docs/examples/{d.name}/SKILL.md: missing description")
    elif len(fm_desc.group(1).strip()) > 1024:
        fail(f"docs/examples/{d.name}/SKILL.md: description exceeds 1024 chars")
    else:
        ok(f"docs/examples/{d.name}: description ok")
if not found:
    print("  (no example skills present)")

print("== Compat manifests and .mcp.json parity ==")
for rel in [".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
            "hooks/hooks.json", "com.github.copilot/hooks/hooks.json", "ai.opencode/hooks/hooks.json"]:
    if load_json(rel) is not None:
        ok(f"{rel}: valid JSON")

cc_path = ROOT / ".mcp.json"
if not cc_path.exists():
    print("  SKIP  .mcp.json absent — parity check skipped (file is optional; see docs/clients/claude-code/)")
else:
    cc = load_json(".mcp.json")
    if cc and mcp:
        a, b = set(cc.get("mcpServers", {})), set(mcp.get("mcpServers", {}))
        if a == b:
            ok(".mcp.json server names match mcp.json")
        else:
            fail(f".mcp.json servers {sorted(a)} != mcp.json servers {sorted(b)}")

print()
if failures:
    print(f"RESULT: FAIL ({len(failures)} problem(s))")
    sys.exit(1)
print("RESULT: PASS")
