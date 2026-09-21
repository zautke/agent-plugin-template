# Codex / ChatGPT kitchen-sink templates

| Template | Target file | Notes |
|---|---|---|
| `codex-plugin.jsonc` | `.codex-plugin/plugin.json` | Compat shim only; canonical metadata lives in root `plugin.json` (`extensions.com.openai`) |
| `openai-extension.jsonc` | `plugin.json` → `extensions.com.openai` | OpenAI presentation payload; no published schema — community-documented fields marked accordingly |
| — | `.agents/plugins/marketplace.json` | See `../../kitchen-sink-templates/marketplace.jsonc` |
| — | `.app.json` | One-line note inside `openai-extension.jsonc`; only needed for ChatGPT app integrations |

No OpenAI JSON schema exists for any of these. Verification = `codex plugin marketplace add ./` + a test install.
