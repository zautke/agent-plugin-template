# GitHub Copilot / VS Code

Status: **native Agent Plugins 1.0 client.** VS Code, Copilot CLI, and the Copilot app all read Agent Plugins packages; VS Code also auto-detects legacy formats (`.github` Copilot format, `.claude-plugin/`, `.plugin/`).

## How VS Code picks a format

Root `plugin.json` with `$schema` = `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` → **Agent Plugins semantics**. Otherwise falls back to Copilot/legacy detection. (GitHub also recognizes v1.1.0 `$schema`; unsupported versions are rejected, not silently loaded.)

## `com.github.copilot/` namespace (this repo)

Per VS Code docs, Copilot-specific components live here; everything else is ignored by other clients:

| Path | Contents |
|------|----------|
| `com.github.copilot/agents/*.agent.md` | Custom agents (frontmatter: `description`, `tools`, optional `model`) |
| `com.github.copilot/commands/*.md` | Slash commands (prompt markdown) |
| `com.github.copilot/rules/*.md` | Repo instruction rules |
| `com.github.copilot/hooks/hooks.json` | Agent hooks (see caveat) |
| `com.github.copilot/lsp.json` | LSP server configs (not included in this template) |

Root `plugin.json` may carry `extensions.com.github.copilot` — this template leaves it empty/absent because Copilot reads the directory directly.

## Caveats (verified 2026-11-30)

- VS Code's *agent-plugin-reference* page documents the **locations** above but not the inner schemas for `agents/`, `commands/`, `rules/`, or `hooks/hooks.json`. Treat the shipped files as starting examples; confirm event names against your installed VS Code Insiders / Copilot CLI docs before relying on hooks.
- Hooks: there are two shapes in play. Claude-style (`hooks` keyed by PascalCase events, Claude tool names) works only in VS Code with `chat.useClaudeHooks` on; the native Copilot format is `{"version": 1, "hooks": {<camelCase event>: [...]}}` with `bash`/`powershell`/`command`, `timeoutSec`, `matcher`, `type: http|prompt`. Verify against the [hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference); see `kitchen-sink-templates/hooks.jsonc`. Never inline secrets; hooks inherit the user's environment.
- Manifest `extensions.com.github.copilot` object shape is not publicly schema'd — keep it minimal or omit it.
- Marketplace publishing goes through GitHub/VS Code marketplaces, not npm.
- Copilot also honors root `AGENTS.md`? No — Agent Plugins clients ignore it; Copilot in VS Code reads repo `.github/copilot-instructions.md` / `AGENTS.md` at the *workspace* level, which is unrelated to plugin loading.

## Token used in hooks

`${PLUGIN_ROOT}` (Agent Plugins root). `${CLAUDE_PLUGIN_ROOT}` is also accepted by VS Code for Claude-format plugins; this template's `com.github.copilot/hooks/hooks.json` uses `${PLUGIN_ROOT}`.

## Kitchen-sink templates

[kitchen-sink-templates/](kitchen-sink-templates/): `agent.agent.md` (custom-agent frontmatter), `hooks.jsonc` (hooks — unverified event vocabulary, flagged inline), `command.prompt.md` (prompt/slash-command file). No published schemas exist for any of these; treat them as documentation, not as validated artifacts.

## Sources

- https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference
- https://docs.github.com/en/copilot/concepts/customizations/plugins
- https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference
- https://github.blog/changelog/2026-08-12-agent-plugins-1-0-in-vs-code-copilot-cli-and-the-copilot-app/
