# Agent Plugins 1.0 — normative summary

Source of truth: https://agent-plugins.org/specification (v1.0.0, status: Published).
Vendored schemas: `schemas/plugin.schema.json`, `schemas/mcp.schema.json`, `schemas/skill.schema.json` (derived).

## Layout (fixed locations)

```
plugin-root/
├── plugin.json      # REQUIRED manifest (§5)
├── skills/          # OPTIONAL; <name>/SKILL.md, immediate children only (§6.1, §7.1)
├── mcp.json         # OPTIONAL; MCP servers (§7.2)
├── <reverse-domain>/ # OPTIONAL client extension directories (§8.2), e.g. com.github.copilot/
└── AGENTS.md        # NOT a plugin component — repo-local agent instructions only
```

## Manifest (`plugin.json`, §5)

- MUST be JSON object; closed top-level set: `$schema`, `name`, `version`, `description`, `author{name,email,url}`, `homepage`, `repository`, `license`, `keywords`, `extensions`.
- Required: `$schema` (exact literal `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`) and `name`.
- Unknown top-level fields: reported and ignored, never fatal. Any OTHER schema violation (wrong type, missing required) is fatal — the client rejects the plugin.
- `name`: 1–64 chars; lowercase `a-z0-9`, `-`, `.`; first/last alphanumeric; no `--` or `..`.
- `extensions`: object keyed by reverse-domain namespace; values MUST be objects. Clients ignore namespaces they don't implement, without validating contents (§8.1).
- `$schema` version must match `mcp.json`'s `$schema` version (§10.1).

## Component discovery (§6)

- Skills: `skills/` immediate subdirectories containing `SKILL.md`. No recursive search. Invalid skill → skipped, others load.
- MCP: `mcp.json` only. Never inline in `plugin.json`, never another path.
- Missing `skills/` or `mcp.json` is not an error. Present but wrong kind (file vs dir / not regular file) → that component type is invalid, others proceed.

## Skills (§7.1)

Must conform to the Agent Skills spec (https://agentskills.io/specification):
`SKILL.md` with YAML frontmatter; required `name` (1–64 chars, `[a-z0-9-]`, no leading/trailing/double hyphens, **must equal the directory name**) and `description` (1–1024 chars; what + when + trigger keywords). Optional: `license`, `compatibility` (≤500 chars), `metadata` (string→string), `allowed-tools` (space-separated). Body is free markdown; keep under ~500 lines; push detail into `references/`, code into `scripts/`, assets into `assets/`. Skill load is 3-tier lazy: metadata (~100 tok) → body → resources on demand.

## MCP servers (`mcp.json`, §7.2)

- Top level: exactly `$schema` + `mcpServers` (object, may be empty). No other fields.
- Each server: `type` + one of three closed variants; unknown field/type → that entry invalid, others still load.
  - `stdio`: `command` (single executable token — bare name or `./`-relative plugin path; NOT a shell string), `args[]`, `env{}`, `cwd` (`./…`, `${PLUGIN_ROOT}…`, or `${PLUGIN_DATA}…` only).
  - `streamable-http`: `url` (absolute http(s), no userinfo/fragment; https required except loopback), `headers{}`.
  - `sse` (legacy): same as streamable-http.
- `${PLUGIN_ROOT}` / `${PLUGIN_DATA}` expand in `args`, `env` values, `cwd` — nowhere else (not `command`, not `env` keys, not `url`, not headers). Non-recursive, exact-token textual replacement; unknown placeholders stay literal.
- Reserved env names `PLUGIN_ROOT`, `PLUGIN_DATA` MUST NOT appear in `env` (invalidates the entry).
- No secrets in `env`/`headers` — they are visible package data. Auth is client-managed.
- Plugin-relative paths MUST start with `./` and resolve inside the plugin root (symlinks resolved); clients reject escapes.
- Clients MUST support at least one of stdio / streamable-http; sse optional.
- Failure isolation (§7.2.2): bad `mcp.json` → MCP disabled, other components load. Bad entry → entry skipped. Unsupported transport → entry skipped.

## Client extensions (§8)

- Manifest data → `extensions.<reverse-domain>` object.
- Files → top-level directory named `<reverse-domain>/` (exactly).
- Namespaces are client-owned; no central registry. Recommended documented ones: `com.github.copilot` (VS Code/Copilot, per VS Code docs), `com.openai` (Codex/ChatGPT, per OpenAI docs). `ai.opencode` in this template is a **provisional choice** (opencode.ai's reverse domain), not an officially published convention — see `clients/opencode/`.

## Environment (§9)

- Client launches stdio servers with `PLUGIN_ROOT` (abs path to plugin root) and `PLUGIN_DATA` (abs path, client-managed, writable, preserved across updates). Both set AFTER `env` overlay.
- `${PLUGIN_ROOT}` = read-only package content; `${PLUGIN_DATA}` = writable persistent state (deps, caches, generated code).

## Versioning (§10)

Plugin `version` SHOULD be semver. `$schema` declares the spec version; mismatched versions between `plugin.json` and `mcp.json` invalidate MCP only.

## Conformance floor for clients (§11)

Load plugin from a dir; select schema by `$schema`; validate closed manifest (with the two non-fatal exceptions); ignore unimplemented extension namespaces; discover components at fixed locations; ≥1 component type; provide `PLUGIN_ROOT`/`PLUGIN_DATA` if launching subprocesses.

## Common mistakes

- Root `AGENTS.md` expecting clients to load it — they won't; only skills/ and mcp.json are discovered. Put instructions in a skill.
- `command: "python server.py"` — must be single token + `args`.
- `cwd: "data"` — must start with `./`, `${PLUGIN_ROOT}`, or `${PLUGIN_DATA}`.
- `env: {"PLUGIN_ROOT": ...}` — reserved, invalidates the server entry.
- Absolute paths in manifests — always plugin-relative `./`.
- Semver violations are NOT fatal; wrong types and missing required fields are.
