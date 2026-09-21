#!/usr/bin/env python3
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(f"❌ {msg}")


def warn(msg: str) -> None:
    warnings.append(f"⚠️  {msg}")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def is_file(rel: str) -> bool:
    return (ROOT / rel).is_file()


def is_dir(rel: str) -> bool:
    return (ROOT / rel).is_dir()


def exists(rel: str) -> bool:
    return (ROOT / rel).exists()


def read_json(rel: str) -> dict | None:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception as exc:
        err(f"Invalid JSON in {rel}: {exc}")
        return None


def parse_frontmatter(content: str, file_path: str) -> dict[str, str] | None:
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", content)
    if not match:
        err(f"{file_path}: Missing YAML frontmatter block (---).")
        return None
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        kv = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if kv:
            data[kv.group(1)] = kv.group(2).strip().strip("\"'")
    return data


def assert_inside_root(target_rel: str, source_file: str) -> None:
    if not isinstance(target_rel, str):
        return
    resolved = (ROOT / target_rel).resolve()
    if resolved != ROOT and ROOT not in resolved.parents:
        err(f'{source_file}: Path "{target_rel}" escapes plugin root.')


def walk_files() -> list[str]:
    results: list[str] = []
    skip_dirs = {".git", "node_modules", "__pycache__", ".venv", "venv"}
    for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        base = Path(dirpath)
        for name in [*dirnames, *filenames]:
            full = base / name
            rel = full.relative_to(ROOT).as_posix()
            real = full.resolve()
            if real != ROOT and ROOT not in real.parents:
                err(f'Symlink "{rel}" resolves outside plugin root ({real}).')
        for filename in filenames:
            results.append((base / filename).relative_to(ROOT).as_posix())
    return results


# ---------------------------------------------------------------------------
# 1. Validate Root plugin.json (Agent Plugins Spec v1.0.0)
# ---------------------------------------------------------------------------
ALLOWED_PLUGIN_KEYS = {
    "$schema",
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "extensions",
}

KEBAB_SLUG = re.compile(r"^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$")
REVERSE_DOMAIN = re.compile(r"^[a-z0-9-]+(\.[a-z0-9-]+)+$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+")

plugin_manifest: dict | None = None
if not is_file("plugin.json"):
    err("Missing required root file: plugin.json")
else:
    plugin_manifest = read_json("plugin.json")
    if isinstance(plugin_manifest, dict):
        for key in plugin_manifest:
            if key not in ALLOWED_PLUGIN_KEYS:
                err(
                    f'plugin.json: Disallowed top-level property "{key}". '
                    'Vendor keys must go inside "extensions".'
                )

        name = plugin_manifest.get("name")
        if not isinstance(name, str) or not KEBAB_SLUG.match(name):
            err(
                f'plugin.json: "name" is required and must be lowercase kebab-case (got "{name}").'
            )

        version = plugin_manifest.get("version")
        if not isinstance(version, str) or not SEMVER.match(version):
            err(
                f'plugin.json: "version" is required and must follow semver (got "{version}").'
            )

        description = plugin_manifest.get("description")
        if not isinstance(description, str) or not description.strip():
            err('plugin.json: "description" is required and must be a non-empty string.')

        extensions = plugin_manifest.get("extensions")
        if extensions is not None:
            if not isinstance(extensions, dict):
                err(
                    'plugin.json: "extensions" must be an object keyed by reverse-domain identifiers.'
                )
            else:
                for ns in extensions:
                    if not REVERSE_DOMAIN.match(ns):
                        err(
                            f'plugin.json: Extension key "{ns}" is not a valid reverse-domain identifier (e.g. "com.openai").'
                        )

# ---------------------------------------------------------------------------
# 2. Validate Root mcp.json (Agent Plugins Spec v1.0.0)
# ---------------------------------------------------------------------------
if exists("mcp.json"):
    if not is_file("mcp.json"):
        err("mcp.json must be a file.")
    else:
        mcp = read_json("mcp.json")
        if isinstance(mcp, dict):
            for key in mcp:
                if key not in {"$schema", "mcpServers"}:
                    err(f'mcp.json: Disallowed top-level property "{key}".')

            servers = mcp.get("mcpServers")
            if not isinstance(servers, dict):
                err('mcp.json: Missing or invalid "mcpServers" object.')
            else:
                for server_name, cfg in servers.items():
                    if not isinstance(cfg, dict):
                        err(f"mcp.json -> {server_name}: Server config must be an object.")
                        continue
                    transport = cfg.get("type")
                    if transport not in {"stdio", "streamable-http", "sse"}:
                        err(
                            f'mcp.json -> {server_name}: Invalid or missing "type" '
                            "(must be stdio, streamable-http, or sse)."
                        )
                    if transport == "stdio":
                        cmd = cfg.get("command")
                        if not isinstance(cmd, str) or not cmd or re.search(r"\s", cmd):
                            err(
                                f'mcp.json -> {server_name}: "command" must be a single executable token with no spaces.'
                            )
                        if "args" in cfg and not isinstance(cfg["args"], list):
                            err(f'mcp.json -> {server_name}: "args" must be an array.')
                    if transport in {"streamable-http", "sse"} and not cfg.get("url"):
                        err(f'mcp.json -> {server_name}: Remote transport requires a "url".')

# ---------------------------------------------------------------------------
# 3. Validate Portable skills/ Directory
# ---------------------------------------------------------------------------
if exists("skills"):
    if not is_dir("skills"):
        err("skills must be a directory.")
    else:
        for entry in sorted((ROOT / "skills").iterdir()):
            if not entry.is_dir():
                warn(
                    f"skills/{entry.name}: Loose file in skills/ root will be ignored; skills must be subdirectories."
                )
                continue
            skill_dir = f"skills/{entry.name}"
            skill_md = f"{skill_dir}/SKILL.md"
            if not KEBAB_SLUG.match(entry.name):
                err(f"{skill_dir}: Skill folder name must be lowercase kebab-case.")
            if not is_file(skill_md):
                err(f"{skill_dir}: Missing required SKILL.md file.")
                continue

            fm = parse_frontmatter((ROOT / skill_md).read_text(encoding="utf-8"), skill_md)
            if fm is not None:
                fm_name = fm.get("name")
                if not fm_name:
                    err(f'{skill_md}: Missing required frontmatter "name".')
                elif fm_name != entry.name:
                    err(
                        f'{skill_md}: Frontmatter name "{fm_name}" does not match folder name "{entry.name}".'
                    )
                if not fm.get("description"):
                    err(f'{skill_md}: Missing required frontmatter "description".')

# ---------------------------------------------------------------------------
# 4. Validate Root Directory Entries & Reverse-Domain Alignment
# ---------------------------------------------------------------------------
KNOWN_ROOT_DIRS = {
    "skills",
    "scripts",
    "assets",
    ".claude-plugin",
    "agents",
    "hooks",
    "commands",
    ".opencode",
}
KNOWN_ROOT_FILES = {
    "plugin.json",
    "mcp.json",
    ".mcp.json",
    ".lsp.json",
    "README.md",
    "LICENSE",
    "AGENTS.md",
    "plugin-tree.schema.yaml",
}
ALLOWED_HIDDEN = {".claude-plugin", ".opencode", ".mcp.json", ".lsp.json"}

declared_extensions = set(
    (plugin_manifest.get("extensions") or {}).keys()
    if isinstance(plugin_manifest, dict) and isinstance(plugin_manifest.get("extensions"), dict)
    else []
)

for entry in sorted(ROOT.iterdir()):
    if entry.name.startswith(".") and entry.name not in ALLOWED_HIDDEN:
        continue
    if entry.is_dir():
        if REVERSE_DOMAIN.match(entry.name):
            if entry.name not in declared_extensions:
                err(
                    f'Root directory "{entry.name}/" has no matching key under '
                    f'"extensions.{entry.name}" in plugin.json.'
                )
        elif entry.name not in KNOWN_ROOT_DIRS:
            warn(f'Unrecognized root directory "{entry.name}/" (ignored by v1.0.0 clients).')
    elif entry.is_file() and entry.name not in KNOWN_ROOT_FILES:
        warn(f'Unrecognized root file "{entry.name}" (ignored by v1.0.0 clients).')

# Check OpenAI referenced hook path if declared
if isinstance(plugin_manifest, dict):
    openai_ext = (plugin_manifest.get("extensions") or {}).get("com.openai")
    if isinstance(openai_ext, dict):
        openai_hook_path = openai_ext.get("hooks")
        if isinstance(openai_hook_path, str):
            assert_inside_root(openai_hook_path, "plugin.json (extensions.com.openai.hooks)")
            if not is_file(openai_hook_path):
                err(
                    f'plugin.json: extensions["com.openai"].hooks points to missing file "{openai_hook_path}".'
                )

# Check Claude Code compatibility shim if present
if is_dir(".claude-plugin"):
    if not is_file(".claude-plugin/plugin.json"):
        err(".claude-plugin/ exists but is missing .claude-plugin/plugin.json.")
    else:
        cc_manifest = read_json(".claude-plugin/plugin.json")
        if isinstance(cc_manifest, dict):
            for field in ("skills", "agents", "hooks", "mcpServers", "commands", "lspServers"):
                val = cc_manifest.get(field)
                if isinstance(val, str):
                    assert_inside_root(val, f".claude-plugin/plugin.json ({field})")
                    if not exists(val):
                        err(
                            f'.claude-plugin/plugin.json: "{field}" points to missing path "{val}".'
                        )


## 5. Global Invariants: Path Traversal & Root Variable Isolation
TEXT_EXTS = {".json", ".md", ".toml", ".ts", ".js", ".mjs", ".py", ".yaml", ".yml"}
for rel in walk_files():
    if Path(rel).suffix not in TEXT_EXTS:
        continue
    content = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
    is_claude_zone = (
        rel == ".mcp.json"
        or rel.startswith(".claude-plugin/")
        or rel.startswith("agents/")
        or rel.startswith("hooks/")
    )
    is_portable_or_vendor_zone = (
        rel == "mcp.json"
        or rel.startswith("com.github.copilot/")
        or rel.startswith("com.openai/")
    )
    if is_portable_or_vendor_zone and "${CLAUDE_PLUGIN_ROOT}" in content:
        err(f"{rel}: Must use ${{PLUGIN_ROOT}} instead of ${{CLAUDE_PLUGIN_ROOT}}.")
    if is_claude_zone and "${PLUGIN_ROOT}" in content:
        err(f"{rel}: Claude Code zone should use ${{CLAUDE_PLUGIN_ROOT}} instead of ${{PLUGIN_ROOT}}.")


## Report
print(f"\nValidating Agent Plugin at: {ROOT}\n")
if warnings:
    print("\n".join(warnings) + "\n")
if errors:
    print("\n".join(errors), file=sys.stderr)
    print(
        f"\nFailed with {len(errors)} error(s) and {len(warnings)} warning(s).\n",
        file=sys.stderr,
    )
    sys.exit(1)
print(f"✅ All checks passed! ({len(warnings)} warning(s))\n")
sys.exit(0)