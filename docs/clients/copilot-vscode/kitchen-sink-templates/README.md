# GitHub Copilot / VS Code kitchen-sink templates

| Template | Target file | Status |
|---|---|---|
| `agent.agent.md` | `com.github.copilot/agents/<name>.agent.md` | Frontmatter verified against GitHub docs (2026-11); tool aliases vary by host |
| `hooks.jsonc` | `com.github.copilot/hooks/hooks.json` | Native Copilot CLI format (`version: 1`, camelCase events, verified against docs.github.com hooks-reference, 2026-10 research in kb); PascalCase = VS Code Local harness |
| `command.prompt.md` | `com.github.copilot/commands/<name>.md` | Treated as a prompt file; VS Code prompt-file semantics; not schema'd in plugin context |

Intentionally omitted: `rules/*.md` (plain Markdown, nothing to enumerate) and `lsp.json` (no published format — see VS Code agent-plugin-reference). If you find an official schema, add it here and in this README.
