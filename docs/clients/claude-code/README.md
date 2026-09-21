# Claude Code

Status: native client of its **own** plugin format; reads this repo's compat layer. Not (yet) documented as an Agent Plugins 1.0 native client. Strategy here: **dual-format** — portable core + Claude-native compat files.

## Files this repo provides for Claude Code

| Path | Purpose |
|------|---------|
| `.claude-plugin/plugin.json` | Claude Code manifest (name/version/author; `$schema` omitted intentionally) |
| `skills/` | Shared with portable format — Claude Code reads the same layout |
| `agents/reviewer.md` | Native subagent (`.md` with frontmatter `name`, `description`, `tools`, `model`) |
| `hooks/hooks.json` | Native hooks; top-level `"hooks"` wrapper; `${CLAUDE_PLUGIN_ROOT}` or `${PLUGIN_ROOT}` for script paths |
| ~~`.mcp.json`~~ | **Not currently shipped** (removed). Claude Code's native MCP format — `type` + `command`/`url` per server, no `$schema`. Template in [kitchen-sink-templates/mcp.jsonc](kitchen-sink-templates/mcp.jsonc); re-add only if you need Claude-Code-specific MCP servers |
| `scripts/post-edit-check.sh` | Hook target, called from `hooks/hooks.json` |

## Notes

- Claude Code's plugin root is the directory you pass to `--plugin-dir` or install via `/plugin`. Only `.claude-plugin/plugin.json` lives inside `.claude-plugin/`; everything else stays at the root.
- Root `plugin.json` (portable) is ignored by Claude Code; duplicate metadata lives in `.claude-plugin/plugin.json`. Keep them in sync (name/version) — `validate.py` checks JSON validity but not sync; do it in review.
- `hooks/hooks.json` here is deliberately shared with Codex (both read root `hooks/hooks.json`). If they diverge, split into client namespaces.
- `${CLAUDE_PLUGIN_ROOT}` is Claude Code's expansion token; portable `${PLUGIN_ROOT}` is used in the portable `mcp.json`.
- Claude Code ignores `com.github.copilot/`, `ai.opencode/`, and other namespace dirs.
- Install for local dev: `claude --plugin-dir /Volumes/MACDEV/agent-plugin-template`, then `/plugin` to inspect. Validate with `claude plugin validate` if available in your version.
- An Agent Plugins-native `com.anthropic.*` namespace does not currently exist in published Anthropic docs; when one lands, migrate per docs/patterns.md §Namespace adoption.

## Kitchen-sink templates

[kitchen-sink-templates/](kitchen-sink-templates/) enumerates every documented field for each Claude Code file this template touches: `plugin.jsonc` (`.claude-plugin/`), `mcp.jsonc` (root `.mcp.json`), `hooks.jsonc`, `agent.md` (subagent frontmatter). Copy, don't edit in place.

## Sources

- Claude Code plugin docs: https://code.claude.com/docs/en/plugins/create , https://code.claude.com/docs/en/plugins/manifest-reference
