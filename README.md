# agent-plugin-template

A multi-client **Agent Plugins 1.0** template: one portable package that works in Claude Code, OpenAI Codex / ChatGPT, OpenCode, and GitHub Copilot / VS Code — with client-specific overlays kept in their own namespaces.

Spec: [Agent Plugins Specification v1.0.0](https://agent-plugins.org/specification) · Schemas vendored in `docs/schemas/` · Docs index: [docs/README.md](docs/README.md)

## Layout

```
plugin.json            Portable manifest (required, Agent Plugins 1.0)
mcp.json               Portable MCP servers (stdio example: servers/example-echo.py)
docs/examples/example-skill/  Example skill (Agent Skills spec) — copy into `skills/` to ship it
servers/example-echo.py  Dependency-free stdio MCP server (echo tool)

com.github.copilot/    GitHub Copilot / VS Code overlay (agents, commands, rules, hooks)
ai.opencode/           OpenCode overlay (provisional namespace)
.claude-plugin/        Claude Code compat manifest
.codex-plugin/         Codex compat manifest
agents/ hooks/             Claude Code native components (+ optional .mcp.json, not shipped)

docs/                  Index, spec summary, schemas/, clients/, examples/, kitchen-sink-templates/, patterns, verification
scripts/validate.py    Conformance checker — run before every commit
AGENTS.md              Instructions for agents working ON this repo (not a plugin component)
```

## Quick start

```sh
python3 -m venv .venv && .venv/bin/pip install jsonschema
.venv/bin/python scripts/validate.py   # expect: RESULT: PASS
```

Install locally:
- **Claude Code**: `claude --plugin-dir /Volumes/MACDEV/agent-plugin-template`
- **Codex**: see `docs/clients/codex/` (marketplace or `@plugin-creator`)
- **VS Code / Copilot**: `Chat: Install Plugin from Folder…` → select this directory
- **OpenCode**: see `docs/clients/opencode/` (community loader)

## Using this as a template

1. Rename `name` in `plugin.json` (+ `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`).
2. Copy `docs/examples/example-skill/` to `skills/<your-skill>/` (or write your own); `skills/` is intentionally empty
3. Replace or delete `servers/example-echo.py`; update `mcp.json`. If you add a Claude-Code `.mcp.json`, keep its server names in sync (validate.py checks).
4. Trim client overlays you don't target; keep the directories you ship valid.
5. Update `README.md`, `CHANGELOG.md`, `LICENSE`, and the `author` block in all three manifests.
6. `scripts/validate.py` must pass.

## Conformance

Portable surface validated against the official schemas; spec-level rules enforced by `scripts/validate.py`; see [docs/verification.md](docs/verification.md) and [docs/patterns.md](docs/patterns.md).
