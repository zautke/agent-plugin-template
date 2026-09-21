# Vendored JSON schemas

Two official schemas (byte-identical copies of the published 1.0.0 artifacts) and one derived schema:

| File | Canonical `$id` | Enforces |
|------|-----------------|----------|
| `schemas/plugin.schema.json` | `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` | Manifest shape: `$schema` const, `name` pattern `^(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$` + maxLength 64, closed top-level set, `author` closed to name/email/url, `extensions` values must be objects |
| `schemas/mcp.schema.json` | `https://agent-plugins.org/schemas/1.0.0/mcp.schema.json` | `mcp.json` shape: closed top-level set; three closed server variants (`stdio` / `streamable-http` / `sse`); `env` propertyNames forbid `PLUGIN_ROOT`/`PLUGIN_DATA`; `cwd` pattern; `headers` = string map |
| `schemas/skill.schema.json` | `https://agent-plugins.org/schemas/1.0.0/skill.schema.json` (derived `$id`, not published) | Agent Skills frontmatter: `name` (1-64, lowercase/hyphen rules), `description` (1-1024), optional `license` / `compatibility` (≤500) / `allowed-tools` / `metadata` (string map). The Agent Skills spec publishes NO official JSON schema; this is derived from the spec text and the `skills-ref` validator (`agentskills/agentskills`, `skills-ref/src/skills_ref/validator.py`). Suitable for editor validation and CI; do not treat it as normative. |
| `schemas/plugin-tree.schema.yaml` | `./plugin-tree.schema.yaml` | YAML JSON Schema for the plugin directory blueprint in `plugin-tree-schema.yaml`. |

Both are JSON Schema draft 2020-12. Clients MUST NOT fetch schemas at load time; they select locally supported validators by `$schema`. We vendor them so `scripts/validate.py` runs offline and so diffs against upstream are reviewable.

## What the schemas do NOT check (and validate.py does)

- Plugin-relative path containment (`./` prefix, stays inside root after resolution, symlinks resolved) — §4.1
- `$schema` version match between `plugin.json` and `mcp.json` — §10.1
- Existence of `command` targets — §7.2.1
- Skill frontmatter (name == dir, name regex, description length) — Agent Skills spec
- `.mcp.json` ↔ `mcp.json` server-name parity (template-specific compat rule; enforced only when `.mcp.json` is present — it is optional and not currently shipped)

## What neither checks (human review)

- Header/env values containing secrets (must not)
- URL rules for streamable-http/sse: https unless loopback; no userinfo, no fragment
- Semantic quality of skill descriptions (trigger keywords)

## Refresh procedure

```sh
curl -fsSL -o docs/schemas/plugin.schema.json https://agent-plugins.org/schemas/1.0.0/plugin.schema.json
curl -fsSL -o docs/schemas/mcp.schema.json   https://agent-plugins.org/schemas/1.0.0/mcp.schema.json
# skill.schema.json is derived — re-derive from skills-ref validator.py, do NOT curl
git diff -- docs/schemas/   # review upstream changes before committing
```

The spec text is authoritative over the schema on conflict (§5.2, §7.2.1). If you find a discrepancy, pin the upstream change in this doc before vendoring.

## `$defs/server` reuse

`mcp.schema.json` exposes `#/$defs/server` so tooling can validate one server entry at a time and preserve §7.2.2 failure boundaries (bad entry skipped; others load). `scripts/validate.py` validates whole-file; extend it with per-server validation if you need isolation semantics.
