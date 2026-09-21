# OpenCode

Status: **no native Agent Plugins support as of 2026-11.** OpenCode loads its own JS/TS plugins (`.opencode/plugins/`, configured via `plugins` in `opencode.json(c)`) and has no documented reverse-domain namespace for Agent Plugins. This template ships a **provisional** `ai.opencode/` extension directory (reverse domain of opencode.ai) for forward compatibility, mirroring the Copilot/Claude layouts.

## Why `ai.opencode/` and not something else

The Agent Plugins spec assigns no namespaces; each client owns its reverse domain. OpenCode controls `opencode.ai` → `ai.opencode`. Until opencode.ai publishes an official namespace, treat `ai.opencode/` here as a convenance, not a contract. Do not rely on it being read.

## Practical paths today (pick one)

1. **Community loader** — `opencode-agent-plugins` (npm): discovers Agent Plugins from `~/.agents/plugins/`, project `.agents/plugins/`, or configured paths; loads skills + MCP into opencode's registries. MCP servers register **disabled** by default; you opt in explicitly.
2. **Native opencode plugin** — write a small `.opencode/plugins/*.ts` that imports `@opencode/plugin` and registers what you need. Most control, least portability.
3. **Symlink skills** — opencode discovers skills from its own skill locations; you can symlink `skills/*/` into `.opencode/skills/` (or the global equivalent). MCP must be wired manually via `opencode.json(c)` `mcp` block.

## What this template includes

| Path | Purpose |
|------|---------|
| `ai.opencode/agents/reviewer.md` | Subagent (`mode: subagent`, tools map) — opencode agent format |
| `ai.opencode/commands/review.md` | Slash-command-style prompt |
| `ai.opencode/hooks/hooks.json` | Hook config (example; event names follow opencode's `tool.execute.*` style where applicable) |

## MCP parity

OpenCode's native MCP config lives in `opencode.json(c)` under `mcp`, with fields `type: "local" | "remote"`, `command`/`url`, `enabled`. The portable `mcp.json` does **not** map 1:1; translate manually or use the community loader. Do not commit an `opencode.json(c)` with machine-specific paths to this repo.

## Env vars

OpenCode does not set `PLUGIN_ROOT`/`PLUGIN_DATA` for Agent Plugins packages natively; the community loader does. If you rely on them, document the requirement and fail fast in scripts.

## Kitchen-sink templates

[kitchen-sink-templates/](kitchen-sink-templates/): `agent.md` (v2 agent frontmatter, with legacy V1 fields marked), `command.md`, `opencode.jsonc` (the `mcp.servers` block — the only place opencode actually reads MCP config; real server examples).

## Sources

- https://opencode.ai/docs/plugins/ and https://opencode.ai/docs/build/plugins/
- Community loader: github.com/Hamza-Abili/opencode-agent-plugins
