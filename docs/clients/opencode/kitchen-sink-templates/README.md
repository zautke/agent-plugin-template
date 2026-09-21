# OpenCode kitchen-sink templates

| Template | Target file | Notes |
|---|---|---|
| `agent.md` | `ai.opencode/agents/<name>.md` | OpenCode v2 frontmatter (verified 2026-11); legacy V1 keys listed but deprecated |
| `command.md` | `ai.opencode/commands/<name>.md` | `subtask` deprecated alias of `subagent` |
| `opencode.jsonc` | `opencode.json(c)` (user/project) | Real MCP server configs; this is where opencode ACTUALLY reads MCP from — not from `ai.opencode/` |

Not covered (no stable public format worth freezing): `.opencode/plugins/*.ts` (TypeScript API; see opencode.ai/docs/plugins).
`ai.opencode/` itself is a provisional namespace for Agent-Plugins-style packaging — opencode has no native plugin manifest. Treat these templates as portable authoring aids, not a loader contract.
