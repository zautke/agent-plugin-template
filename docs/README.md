# docs/ — Template documentation index

This folder is the **documentation and conformance layer** of the template. Its primary audience is agents (and the humans supervising them) working on or with this plugin. It exists for three purposes:

1. **Agent instruction** — what an agent must know to use, extend, or verify this template correctly.
2. **Reference** — normative summaries of the Agent Plugins 1.0 spec, the vendored JSON schemas, and per-client behavior.
3. **Schematic and pattern enforcement** — the naming, layout, and placeholder rules that keep the template conformant; violations are caught by `scripts/validate.py`.

## Reading order

| # | Doc | What it covers |
|---|-----|----------------|
| 1 | [specification.md](specification.md) | Agent Plugins 1.0 normative summary: layout, manifest, skills, MCP, extensions, placeholders |
| 2 | [schemas.md](schemas.md) | The vendored JSON schemas in [`schemas/`](schemas/) (two official, one derived), what they enforce, spec-vs-schema gaps |
| 3 | [clients/claude-code/](clients/claude-code/README.md) | Claude Code: native format + compat strategy |
| 4 | [clients/codex/](clients/codex/README.md) | OpenAI Codex / ChatGPT plugins |
| 5 | [clients/opencode/](clients/opencode/README.md) | OpenCode (native + Agent Plugins via community loader) |
| 6 | [clients/copilot-vscode/](clients/copilot-vscode/README.md) | GitHub Copilot / VS Code / Copilot CLI |
| 7 | [patterns.md](patterns.md) | Schematic patterns & enforcement rules (AGENTS.md→skill, namespacing, placeholders) |
| 8 | [verification.md](verification.md) | How to run and extend `scripts/validate.py`; CI wiring |
| 9 | [examples/](examples/) | Worked example plugin components (e.g. `example-skill/`) — copy these, not the kitchen-sink templates |
| 10 | [kitchen-sink-templates/](kitchen-sink-templates/) | One annotated file per portable schema listing EVERY property (REQUIRED vs optional); real values where the file describes real-world surfaces; for authoring reference, not for copying verbatim. Includes `marketplace.jsonc` (Codex marketplace index) |
| 11 | [clients/*/kitchen-sink-templates/](clients/) | Per-client kitchen sinks: Claude Code (`plugin.jsonc`, `mcp.jsonc`, `hooks.jsonc`, `agent.md`), Codex (`codex-plugin.jsonc`, `openai-extension.jsonc`), Copilot/VS Code (`agent.agent.md`, `hooks.jsonc`, `command.prompt.md`), OpenCode (`agent.md`, `command.md`, `opencode.jsonc`) |
| 12 | [ai-mode-agent-plugins-capture.md](ai-mode-agent-plugins-capture.md) | Verbatim-ish capture of a Google AI Mode session on AGENTS.md/agent.md patterns in Agent Plugins (turns 1–8); unverified third-party output, superseded by spec/schemas where they conflict |

## Source of truth hierarchy

1. The normative spec at https://agent-plugins.org/specification (text wins over schema on conflict).
2. Vendored schemas in [`schemas/`](schemas/) — `plugin.schema.json` and `mcp.schema.json` are byte-identical copies of the published 1.0.0 schemas (refresh commands in `schemas.md`); `skill.schema.json` is a derived schema (the Agent Skills spec publishes no official JSON Schema).
3. These docs.
4. Code and comments in the repo.

If this folder disagrees with the spec, the spec wins — file an issue and fix the doc.

## Conventions

- All client-specific material names its namespace explicitly (`com.github.copilot`, `ai.opencode`, compat dirs `.claude-plugin/`, `.codex-plugin/`).
- Nothing in this folder is loaded by plugin clients at runtime; it is documentation only.
- Every claim about client behavior cites the doc it came from, inline.
