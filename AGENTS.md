# AGENTS.md — instructions for agents working ON this repository

This file guides agents contributing to the template itself. It is NOT a plugin component; Agent Plugins clients ignore it. Shipped, user-facing instructions live in `skills/`.

## Layout contract

- Portable (spec) surface: `plugin.json`, `mcp.json`, `skills/`. Never move these.
- Client overlays: `com.github.copilot/`, `ai.opencode/` (extension namespaces), plus compat manifests `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`.
- Claude Code native components: `agents/`, `hooks/hooks.json`; optional `.mcp.json` (not currently shipped).
- Docs are normative for this repo: `docs/` — read `docs/README.md` first.

## Rules

1. After ANY edit to `plugin.json`, `mcp.json`, `.mcp.json` (if present), or `skills/**/SKILL.md`, run `scripts/validate.py` and keep it green.
2. Never commit secrets. MCP auth is client-managed; `headers`/`env` carry no credentials.
3. If you add `.mcp.json`, keep its server names in sync with `mcp.json` (validate.py checks when present).
4. Paths in manifests must start with `./` and stay inside the plugin root. Never use absolute paths or `..`.
5. Client-specific fields belong in that client's namespace only, never at portable top level.
6. New skills: copy `docs/examples/example-skill/` into `skills/`, rename, keep `name` == directory.

## Verification

`scripts/validate.py` validates both JSON manifests against the vendored official schemas in `docs/schemas/`, checks skill frontmatter, and checks `.mcp.json` parity when present. CI-equivalent: run it before every commit.
