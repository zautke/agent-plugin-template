# Plugin layout rules (Copilot)

- Portable components live ONLY in `skills/` and `mcp.json` (root).
- Copilot-specific files live ONLY under `com.github.copilot/`.
- Claude compat files live in `.claude-plugin/`, root `agents/`, `hooks/` (`.mcp.json` optional, not shipped).
- Codex compat metadata lives in `.codex-plugin/plugin.json` and `extensions.com.openai` in root `plugin.json`.
- Never put secrets in any committed file; MCP auth is client-managed.
