# Reference capture — Google AI Mode: "best pattern to include official spec agent.md files in a official Agent Plugins Specification plugin"

Captured from the active tab (Google Search AI Mode session, in-page timestamps 8:41–9:12 PM). The tab is a seven-turn conversation between the user and Google AI Mode about how AGENTS.md / agent.md files fit into an Agent Plugins Specification v1.0.0 plugin.

**Status of this document: unverified third-party output.** AI Mode answers synthesize web sources and are not authoritative. Where anything here conflicts with [specification.md](specification.md), the vendored schemas, or the normative spec at https://agent-plugins.org/specification, the spec wins (see docs/README.md "Source of truth hierarchy"). Claims are preserved as the model stated them, not endorsed. UI chrome (buttons, "Copied to clipboard", SVG diagram payloads) has been stripped; the Q&A substance and code blocks are transcribed.

## Turn 1 — AGENTS.md vs SKILL.md

**Q:** best pattern to include official spec agent.md files in a official Agent Plugins Specification plugin

**A (summary):** Convert AGENTS.md instructions into an Agent Skill (`skills/<name>/SKILL.md`) rather than shipping a standalone AGENTS.md at the plugin root. Under Agent Plugins Specification v1.0.0, conformant clients discover components in `skills/` and `mcp.json`; a root AGENTS.md is meant for project repositories and is ignored by plugin clients. Structure:

```
my-plugin/
├── plugin.json                  # Required manifest
├── AGENTS.md                    # Optional: ONLY for developing this plugin repo
└── skills/
    └── coding-standards/        # Discovered by all conformant clients
        ├── SKILL.md             # Core AGENTS.md rules + YAML frontmatter
        └── references/          # Optional: detailed style guides / examples
            └── architecture.md
```

Steps given:
1. Create the skill folder; move AGENTS.md instructions into `skills/<skill-name>/SKILL.md`; add required `name` and `description` frontmatter.
2. Optimize `description` for discovery — skills load on demand, not automatically; include trigger phrases and 3–7 keywords.
3. Split large rulebooks into `references/` and link from SKILL.md; keep SKILL.md concise to save context tokens.
4. Use reverse-domain namespaces only for client-specific overrides (e.g. `com.github.copilot/`, `com.openai/`) while keeping the core SKILL.md portable.

## Turn 2 — Subagents inside skills

**Q:** skills can have subagents defined in them. how does the plugin spec say to treat these?

**A (summary):** The Agent Plugins Specification v1.0.0 explicitly excludes subagents from the portable contract; subagent definitions inside a skill are treated as opaque supporting files (the Agent Skills spec does not define subagents either).

- **Discovery stays flat:** conformant clients scan `skills/` one level deep for immediate child directories containing SKILL.md; nested subagents are not auto-discovered as standalone plugin components.
- **Extra files are allowed:** `scripts/`, `references/`, `assets/` are conventions, not a strict allowlist. Extra subdirectories (e.g. `agents/`) inside a skill don't invalidate it, provided paths stay inside the plugin root.
- **Client-specific runtime behavior:** clients that don't understand subagent frontmatter/subdirectories ignore them or treat them as plain reference files; only a client with that extension executes the subagent logic.
- **Dedicated namespaces:** standalone subagent definitions (not embedded in a skill) belong in a reverse-domain client extension folder (e.g. `com.anthropic.claude-code/`, `com.github.copilot/`), not at the plugin root.

Recommended portability pattern:
1. Keep SKILL.md self-contained so the primary agent can execute the workflow directly without subagent support.
2. Isolate subagent prompts in a subdirectory (`skills/<skill-name>/agents/` or `references/`) and instruct the primary agent in SKILL.md to delegate when subagent spawning is available.
3. Avoid breaking frontmatter validation: stick to standard Agent Skills YAML frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`); put proprietary subagent hints inside the free-form `metadata` map so strict validators don't reject the skill.

## Turn 3 — Merging reverse-domain extensions with portable skills; per-client agents & hooks; metadata frontmatter

**Q:** (claude code, opencode, codex, github copilot, vscode — distinct mcp tool set) can i have compliant skills, and then do the extension reverse-domain content get merged with the exposed skills if matched by the consuming client? so i could write separate agents/ files compliant for each? if so does this work for hooks? how can i best leverage the metadata frontmatter portably?

**A (summary):** Yes — ship portable `skills/` + `mcp.json` alongside separate reverse-domain directories per client; the consuming client loads the portable core and its own namespace, ignoring the rest. The spec does NOT define automatic file merging; each client defines how its own namespace loads alongside portable skills.

```
my-plugin/
├── plugin.json                  # Portable manifest + "extensions" map
├── mcp.json                     # Portable MCP servers shared by all agents
├── skills/
│   └── deploy-workflow/
│       └── SKILL.md
├── com.github.copilot/          # Read by VS Code & GitHub Copilot
│   ├── agents/reviewer.agent.md
│   └── hooks/hooks.json
├── com.anthropic.claude-code/   # Read by Claude Code
│   ├── agents/reviewer.md
│   └── hooks/hooks.json
└── com.openai/                  # Read by OpenAI Codex
    └── agents/reviewer.toml
```

- **Does it merge with skills?** Not a literal file merge. The client registers portable skills/mcp.json in the session and registers its own namespace's agents/hooks. SKILL.md can tell the primary agent to invoke a specialized subagent by name — since both the skill and that client's agents/ definition are active, the handoff works natively.
- **Does this work for hooks?** Yes. Hooks are excluded from the v1 portable core and belong in each client's reverse-domain directory (`com.github.copilot/hooks/hooks.json`, `com.anthropic.claude-code/hooks/hooks.json`, or `extensions["com.openai"]` hook settings in Codex). Shared shell scripts go in top-level `scripts/` or inside the skill folder, referenced via `${PLUGIN_ROOT}`.

Client nuances (as stated by AI Mode):
- VS Code & GitHub Copilot: both read `com.github.copilot/` (`agents/*.agent.md`, `hooks/hooks.json`).
- Codex: TOML custom agents; OpenAI-specific hook/MCP overrides via `extensions["com.openai"]` in plugin.json.
- OpenCode: loads standard `skills/` and `mcp.json` natively; check OpenCode's current extension namespace docs before adding a custom directory, or rely on native agent config.

**Distinct MCP tool sets, two-layer pattern:**
1. Declare all MCP servers once in root `mcp.json` with explicit transports (`stdio` or `streamable-http`).
2. Scope tools per subagent in each client's namespace:
   - `com.github.copilot/agents/*.agent.md` — `tools:` frontmatter array (e.g. `scanner-mcp/*`, `read`, `search`).
   - `com.anthropic.claude-code/agents/*.md` — `tools:` / `disallowedTools:` frontmatter.
   - `com.openai/` — bind MCP server mappings to the role via `extensions["com.openai"]`.

**Metadata frontmatter (Agent Skills spec):** `metadata` is a free-form `Record<string, string>`; conformant validators ignore unknown keys inside it while rejecting unknown *top-level* frontmatter fields — the safest place for cross-client hints:

```yaml
---
name: security-audit
description: Run automated security and dependency audits. Use when reviewing PRs, auth flows, or infrastructure changes.
allowed-tools: Bash(npm audit:*) Read
metadata:
  author: your-org
  version: "1.2.0"
  subagent: security-reviewer
  required-mcp: snyk-scanner, github-security
  fallback-mode: inline
---
```

- Document delegation contracts (`subagent`, `required-mcp`) in metadata; SKILL.md body instructs: "If the security-reviewer subagent is available, delegate; otherwise execute the steps below using snyk-scanner."
- Keep metadata values strings — quote numbers/booleans (`"1.2.0"`, `"true"`).
- Use top-level `allowed-tools` sparingly — only portable tool patterns guaranteed to exist in mcp.json; clients handle unrecognized tool names differently.

## Turn 4 — SOTA starter template (Copilot, Claude Code, Codex, OpenCode, VS Code)

**Q:** A complete plugin.json + mcp.json starter template wired up for Copilot, Claude Code, and Codex (+opencode and vscode), web search for compliant SOTA knowledge as of today's date.

**A (summary):** two compatibility caveats up front:
- Claude Code's native format: VS Code, Copilot and Codex natively read root `plugin.json`; Claude Code still expects `.claude-plugin/plugin.json` (plus top-level `agents/` / `hooks/`). Unknown directories are ignored by v1.0.0 validation, so both can coexist.
- OpenCode's plugin model is JS/TS event-hook modules; OpenCode natively discovers `skills/*/SKILL.md` and `.opencode/agents/*.md`. `skills/` works out of the box; provide `.opencode/agents/` or document the mcp snippet for `opencode.json`.

Reference layout proposed:

```
multi-agent-starter/
├── plugin.json                    # Agent Plugins v1.0.0 manifest (VS Code, Copilot, Codex)
├── mcp.json                       # Agent Plugins v1.0.0 MCP servers (all conformant clients)
├── skills/code-audit/SKILL.md     # Portable skills (all 5 clients)
├── scripts/pre-commit-check.mjs   # Shared hook/tool scripts (${PLUGIN_ROOT})
├── com.github.copilot/agents/auditor.agent.md
├── com.github.copilot/hooks/hooks.json
├── com.openai/agents/auditor.toml
├── com.openai/hooks.json
├── .claude-plugin/plugin.json     # Claude Code compat shim
├── agents/auditor.md              # Claude Code native subagent location
└── hooks/hooks.json               # Claude Code native hooks location
```

Key snippets given:

Root `plugin.json` (note the claim: unknown *top-level* fields are fatal; vendor config must live in `extensions.<reverse-domain>`):

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "multi-agent-starter",
  "version": "1.0.0",
  "description": "Portable skills and MCP servers with specialized subagents for Copilot, VS Code, Codex, Claude Code, and OpenCode.",
  "license": "MIT",
  "keywords": ["audit", "security", "workflow"],
  "extensions": {
    "com.github.copilot": { "displayName": "Multi-Agent Starter" },
    "com.openai": {
      "interface": { "displayName": "Multi-Agent Starter", "shortDescription": "Code audit skills, MCP servers, and subagents", "category": "Developer Tools" },
      "hooks": "./com.openai/hooks.json",
      "mcpServers": { "docs-mcp": { "enabled": true }, "scanner-mcp": { "enabled": true } }
    },
    "ai.opencode": { "agentDir": "./.opencode/agents" }
  }
}
```

Root `mcp.json` (explicit `"type"` required; command is a single executable token):

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "docs-mcp":    { "type": "streamable-http", "url": "https://docs.example.com/mcp", "headers": { "Authorization": "Bearer ${DOCS_API_TOKEN}" } },
    "scanner-mcp": { "type": "stdio", "command": "node", "args": ["${PLUGIN_ROOT}/scripts/scanner-server.mjs", "--cache-dir", "${PLUGIN_DATA}/cache"], "env": { "LOG_LEVEL": "info" } }
  }
}
```

Client subagents:
- `com.github.copilot/agents/auditor.agent.md` — frontmatter `tools: [scanner-mcp/*, read, search]`, "Do not modify files directly".
- `com.openai/agents/auditor.toml` — `name`, `description`, `model = "gpt-5-codex"`, `sandbox_mode = "read-only"`, `developer_instructions`.
- `.claude-plugin/plugin.json` shim — `{ "name": ..., "version": ..., "skills": "./skills/", "mcpServers": "./mcp.json", "agents": "./agents/", "hooks": "./hooks/hooks.json" }`.
- `agents/auditor.md` (Claude Code) — `tools: Read, Grep, Glob, mcp__scanner-mcp__*`, `disallowedTools: Write, Edit, Bash`.

Portable skill glue `skills/code-audit/SKILL.md` — frontmatter `metadata: { version, preferred-subagent: auditor, required-mcp: scanner-mcp }`; body instructs: delegate to `auditor` if available, else call `scanner-mcp` tools directly (fallback for clients without subagents).

## Turn 5 — Hooks templates & master plugin file with all accepted props

**Q:** The matching hooks.json templates using `${PLUGIN_ROOT}` vs. `${CLAUDE_PLUGIN_ROOT}`, then a master template plugin file with all accepted props for the main and extensions.

**A (summary):**

Copilot/OpenAI-style hooks (`com.openai/hooks.json`, referenced via `extensions["com.openai"].hooks`) — camelCase events, `timeoutSec`:

```json
{
  "version": 1,
  "hooks": {
    "sessionStart": [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/session-hook.mjs\" start", "timeoutSec": 10 } ],
    "preToolUse":   [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/guard-hook.mjs\"", "timeoutSec": 15 } ],
    "postToolUse":  [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/audit-hook.mjs\"", "timeoutSec": 15 } ]
  }
}
```

Claude Code hooks (`hooks/hooks.json`) — PascalCase events, `matcher`, seconds `timeout`, `${CLAUDE_PLUGIN_ROOT}` / `${CLAUDE_PLUGIN_DATA}`:

```json
{
  "hooks": {
    "SessionStart": [ { "hooks": [ { "type": "command", "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/session-hook.mjs\" start", "timeout": 10 } ] } ],
    "PreToolUse":   [ { "matcher": "Write|Edit|Bash", "hooks": [ { "type": "command", "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/guard-hook.mjs\"", "timeout": 15 } ] } ],
    "PostToolUse":  [ { "matcher": "Write|Edit", "hooks": [ { "type": "command", "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/audit-hook.mjs\"", "timeout": 15 } ] } ]
  }
}
```

Claude Code events enumerated: `PreToolUse`, `PostToolUse`, `Stop`, `SubagentStop`, `SessionStart`, `SessionEnd`, `UserPromptSubmit`, `PreCompact`, `Notification`.

Master root `plugin.json` with all accepted props (as given by AI Mode — `$schema`, `name`, `version`, `description`, `author{name,email,url}`, `homepage`, `repository`, `license`, `keywords`, `extensions`). Extension namespaces and accepted shapes, as stated:
- `com.github.copilot` — auto-discovers `agents/`, `commands/`, `rules/`, `hooks/hooks.json`, `lsp.json` by folder convention; no extra manifest keys needed.
- `com.openai` — accepts `interface` (`displayName`, `shortDescription`, `longDescription`, `developerName`, `category`, `capabilities`, `websiteURL`, `privacyPolicyURL`, `termsOfServiceURL`, `defaultPrompt`, `brandColor`, `composerIcon`, `logo`, `screenshots`), `hooks`, `mcpServers`, `apps`.
- `ai.opencode` — OpenCode has no native Agent Plugins extensions loader; uses JS/TS plugin modules (`@opencode-ai/plugin`) or `opencode.json`. Keeping `ai.opencode` in `extensions` is schema-valid metadata for tooling/installers only.

Full `extensions` example (transcribed):

```json
{
  "extensions": {
    "com.github.copilot": { "displayName": "Enterprise Workflow Suite" },
    "com.openai": {
      "interface": {
        "displayName": "Enterprise Workflow Suite",
        "shortDescription": "Audit skills, MCP servers, and specialized subagents",
        "longDescription": "Provides portable coding standards, automated hooks, and isolated subagents for code review and security scanning.",
        "developerName": "Platform Engineering",
        "category": "Developer Tools",
        "capabilities": ["Interactive", "Write"],
        "websiteURL": "https://example.com",
        "privacyPolicyURL": "https://example.com",
        "termsOfServiceURL": "https://example.com",
        "defaultPrompt": ["Audit this repository for security risks", "Review recent changes against team standards"],
        "brandColor": "#0F172A",
        "composerIcon": "./assets/icon-composer.png",
        "logo": "./assets/logo.png",
        "screenshots": ["./assets/screenshot-1.png"]
      },
      "hooks": "./com.openai/hooks.json",
      "mcpServers": { "docs-mcp": { "enabled": true }, "scanner-mcp": { "enabled": true } }
    }
  }
}
```

Full `mcp.json` with all three transports (as given):

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "scanner-mcp":       { "type": "stdio", "command": "node", "args": ["${PLUGIN_ROOT}/scripts/scanner-server.mjs", "--data-dir", "${PLUGIN_DATA}/scanner"], "cwd": "${PLUGIN_ROOT}", "env": { "NODE_ENV": "production" } },
    "docs-mcp":          { "type": "streamable-http", "url": "https://example.com", "headers": { "Authorization": "Bearer ${DOCS_API_TOKEN}" } },
    "legacy-events-mcp": { "type": "sse", "url": "https://example.com", "headers": { "X-API-Key": "${EVENTS_API_KEY}" } }
  }
}
```

## Turn 6 — YAML "schema" for the plugin directory tree

**Q:** i need a "json schema" but not json (yaml?) for the agent-plugin directory itself

**A:** (only the question heading is visible in the captured page; the answer body is not reliably recoverable from the tab. This turn apparently led to the empty `docs/schemas/plugin-tree-schema.yaml` visible in the working tree — see "Open items" below.)

## Turn 7 — Extensions must live in `extensions`?

**Q:** all reverse-domain entries need to be in an extensions object, right?

**A:** (heading visible in tab; answer body not captured. Consistent with the spec as vendored here: yes — client-specific manifest data belongs under `extensions.<reverse-domain>` in `plugin.json`, and client-specific *files* under a top-level `<namespace>/` directory. See the `clients/` docs.)

## Turn 8 — Whole-tree validation script

**Q:** i need a validation script that runs the ENTIRE plugin-tree schema against the existing root dir (and children) … in python please

**A:** (heading visible in tab; answer body not captured. Related: `scripts/validate.py` in this repo validates manifests against the vendored JSON schemas plus spec-level rules; it does not implement a whole-tree YAML schema.)

## Open items / anomalies

- `docs/schemas/plugin-tree-schema.yaml` exists in the working tree, 0 bytes, not created by the assistant in this session. Apparently produced during/after Turn 6. Left in place; needs content or deletion (user decision).
- Everything attributed above to "AI Mode" is unverified model output. Notably unverified: Codex `extensions["com.openai"]` shape (`hooks`, `mcpServers`, `apps`, `interface.*`), Copilot auto-discovery claims, Claude Code `.claude-plugin/plugin.json` shim fields, and the "unknown top-level fields are fatal" claim (this repo's `plugin.json` and the vendored `plugin.schema.json` use `additionalProperties: false`, which supports it — see `docs/schemas.md`).
- The repo's own reference points for these topics: [clients/claude-code/](clients/claude-code/README.md), [clients/codex/](clients/codex/README.md), [clients/opencode/](clients/opencode/README.md), [clients/copilot-vscode/](clients/copilot-vscode/README.md), [kitchen-sink-templates/](kitchen-sink-templates/), [specification.md](specification.md).

## Sources cited by AI Mode in the session

- Agent Plugins Specification — https://agent-plugins.org/specification (and its /skills and /client-extensions guides)
- Agent Skills Specification — https://agentskills.io/specification
- Visual Studio Code — Agent plugin authoring reference — https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference
- AGENTS.md — https://agents.md/
- GitHub — agentplugins/agent-plugins-example; agent-plugins-spec README
- Blake Crosley — "Agent Plugins 1.0: One Package Format for Every AI Agent"
- flaviocopes.com — "What is the Agent Plugins Specification?"
- dsebastien.net — "Agent Plugins Specification"
- xplainx.ai — "Agent Plugins: OpenAI, AWS, Cursor, GitHub Standard (2026)"
- Rafferty Uy — "Claude Code, GitHub Copilot & OpenAI Codex"
- ungerai.com — "GitHub Copilot Chat vs. Codex vs. Claude Code in VS Code"
- developersdigest.tech — "Agent Plugins 1.0.0"
- AAIF — "Agent Plugins 1.0: Portable Package Format for AI Skills"
