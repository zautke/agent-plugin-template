# OpenAI Codex / ChatGPT plugins

Status: **native Agent Plugins 1.0 client** (Codex, ChatGPT, and the shared universal plugin directory). Root `plugin.json` with the canonical `$schema` is the preferred portable manifest.

## Files this repo provides for Codex

| Path | Purpose |
|------|---------|
| `plugin.json` (root) | Portable manifest; `extensions.com.openai` carries OpenAI-specific presentation (displayName, capabilities, defaultPrompt, …) |
| `.codex-plugin/plugin.json` | Compatibility overlay (fallback when `extensions.com.openai` is absent). Only `plugin.json` lives inside `.codex-plugin/`; everything else stays at root |
| `mcp.json` | Portable MCP config — note: differs from OpenAI's legacy `.mcp.json` (which uses `"type": "http"` and no `$schema`). The portable format declares transport `type` explicitly (`stdio` / `streamable-http` / `sse`) |
| `skills/` | Shared portable skills |
| `hooks/hooks.json` | Shared with Claude Code; Codex reads root `hooks/hooks.json` (manual installs / desktop plugins only) |

## Key rules (from OpenAI docs)

- `extensions.com.openai` **replaces** the `.codex-plugin/` overlay when present — they are not merged. Keep root identity fields canonical; put only OpenAI presentation/mapping/hook data under `com.openai`.
- Paths in `extensions.com.openai` and `.codex-plugin/plugin.json` start with `./`, stay inside the root.
- `extensions.com.openai.onboardingSkill` (optional) points at a packaged `SKILL.md`, e.g. `./skills/<skill>/SKILL.md` of a shipped skill (see `docs/examples/example-skill/` for a reference skill).
- Registered MCP server mappings go in `.app.json` referenced by `extensions.com.openai.apps`. `.app.json` is NOT included in this template — add it only if you ship ChatGPT app integrations.
- Publishing: universal plugin directory shared by ChatGPT and Codex; public plugins are reviewed before listing. Local testing uses a marketplace entry (`.agents/plugins/marketplace.json`) or `@plugin-creator`.
- OpenAI also accepts legacy `.codex-plugin/plugin.json` with `"skills": "./skills/"` and `"mcpServers": "./mcp.json"` — that is what our compat file does.

## Kitchen-sink templates

[kitchen-sink-templates/](kitchen-sink-templates/) holds the fully-enumerated references: `codex-plugin.jsonc` (legacy compat manifest), `openai-extension.jsonc` (`extensions.com.openai` payload; no published schema). The `.agents/plugins/marketplace.json` marketplace index kit lives at [../../kitchen-sink-templates/marketplace.jsonc](../../kitchen-sink-templates/marketplace.jsonc).

## Sources

- https://developers.openai.com/plugins/build/plugins (packaging, portable layout, `com.openai`)
- https://developers.openai.com/plugins/concepts/plugins (plugin architecture)
