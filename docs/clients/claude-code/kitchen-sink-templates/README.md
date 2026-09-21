# Claude Code kitchen-sink templates

Full-enumeration references for every Claude-Code-specific file in this template. Real data, no placeholders unless marked `REQUIRED —`. Not shipped to plugins; copy and adapt.

| Template | Target file | What it covers |
|---|---|---|
| `plugin.jsonc` | `.claude-plugin/plugin.json` | Every manifest key, incl. `userConfig`, `lspServers`, `experimental.*`; load-time strip-vs-error behavior |
| `mcp.jsonc` | `.mcp.json` (plugin root) | stdio / http / sse servers with real public endpoints; no `$schema` — Anthropic publishes none |
| `hooks.jsonc` | `hooks/hooks.json` | File wrapper requirement, full event catalog, handler fields |
| `agent.md` | `agents/<name>.md` | Every subagent frontmatter field (verified 2026-11-30), plugin-agent caveats |

Not included (deliberately): `marketplace.json` (Claude's marketplace format is documented at code.claude.com/docs/en/plugins/marketplace-reference; nothing verified locally), skill frontmatter (portable — see `../../kitchen-sink-templates/SKILL.md`).
`.mcp.json` is documented here but NOT currently shipped in this repo (it was removed from the working tree) — the portable `mcp.json` is the source of truth; re-add one only if you need Claude Code parity, keeping server names in sync (`scripts/validate.py` checks this when present).
No Anthropic JSON schemas exist for any of these; `claude plugin validate --strict` is the authoritative check.
