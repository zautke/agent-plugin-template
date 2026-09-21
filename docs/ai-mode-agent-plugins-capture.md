# AI Mode Agent Plugins conversation — reference transcription

Source page: [best pattern to include official spec agent.md files in a official Agnet Plugins SPecification plugin - Google Search](https://www.google.com/search?q=best+pattern+to+include+official+spec+agent.md+files+in+a+official+Agnet+Plugins+SPecification+plugin&oq=best+pattern+to+include+official+spec+agent.md+files+in+a+official+Agnet+Plugins+SPecification+plugin&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQIRiPAtIBCTQwODk4ajBqOagCBrACAfEFoLR3ksAU03Y&sourceid=chrome&source=chrome.ob&ie=UTF-8&mstk=AUtExfAO_RV0Dks7Wo4B5fNwfd7TBXPYXU0_Qn8xsmsx34rALICRvo-Pk2d-EAObbLc4Y3k_PXlBlcCLqG1mzhNMD7JUUVNbCPiZuv8-mFWiSsRLQ88Tr1zXdYhVhSnS258pxdFKZ97FWT0MzzScflCpD2rxZfDKQ2pFtotJTQGSO0KG_DUdxFN4cLTn1xUjoEu0-vUa_NNq0nYpKzIWPqwYM3fa-Mjh0cYKH4JPvP3bBYfVPXhqBbqIx3ET3yOvJaJDxu7N0XihoZo8oQ&csuir=1&aioh=3&mtid=cvAMa46wDc6VruEPzeefsAQ&udm=50#aof=1)

> Transcribed from the active tab's extracted page content. The content below preserves the conversation and extracted reference material; browser controls and decorative UI are not reproduced.

---

Notebooks

AI Mode Conversation: best pattern to include official spec agent.md files in a official Agnet Plugins SPecification plugin

You said: best pattern to include official spec agent.md files in a official Agnet Plugins SPecification plugin

AI Mode reply for best pattern to include official spec agent.md files in a official Agnet Plugins SPecification plugin

Shared

You said: skills can have subagents defined in them. how does the plugin spec say to treat these>

AI Mode reply for skills can have subagents defined in them. how does the plugin spec say to treat these>

You said: - claude code, opencode, codex, github copilot, vscode - distinct mcp tool set so can i have compliants skills, and then do the extension reverse-domain content get merged with the exposed skills if matched by the consuming client? so i could write separate agents/ files compliant for each? (com.github.copilot/ or com.openai/, etc?) if so does this work for hooks? how can i best leverage the metadata frontmatter portably?

AI Mode reply for - claude code, opencode, codex, github copilot, vscode - distinct mcp tool set so can i have compliants skills, and then do the extension reverse-domain content get merged with the exposed skills if matched by the consuming client? so i could write separate agents/ files compliant for each? (com.github.copilot/ or com.openai/, etc?) if so does this work for hooks? how can i best leverage the metadata frontmatter portably?

You said: A complete plugin.json + mcp.json starter template wired up for Copilot, Claude Code, and Codex,*opencode and vscode) web search for compliant sota knowledge as of todays date

AI Mode reply for A complete plugin.json + mcp.json starter template wired up for Copilot, Claude Code, and Codex,*opencode and vscode) web search for compliant sota knowledge as of todays date

You said: The matching hooks.json templates using ${PLUGIN_ROOT} vs. ${CLAUDE_PLUGIN_ROOT} then a master template plugin files with all accepted props for the main and extensions i asked for

AI Mode reply for The matching hooks.json templates using ${PLUGIN_ROOT} vs. ${CLAUDE_PLUGIN_ROOT} then a master template plugin files with all accepted props for the main and extensions i asked for

You said: i need a "json schema" but not json (yaml?) for the agent-plugin directory itself

AI Mode reply for i need a "json schema" but not json (yaml?) for the agent-plugin directory itself

You said: all reverse-domain entries need to be in an extensions object, right?

AI Mode reply for all reverse-domain entries need to be in an extensions object, right?

You said: i need a validation script that that runs the ENTIRE plugin-tree schema against the exist root dir (and children)

AI Mode reply for i need a validation script that that runs the ENTIRE plugin-tree schema against the exist root dir (and children)

You said: in python please

AI Mode reply for in python please

AGENTS.md

skills/<name>/SKILL.md

skills/

mcp.json

my-plugin/ ├── plugin.json # Required manifest [0.6.5] ├── AGENTS.md # Optional: ONLY for developing this plugin repo [1.2.2] └── skills/ └── coding-standards/ # Discovered by all conformant clients [0.6.5] ├── SKILL.md # Your core AGENTS.md rules + YAML frontmatter [0.6.5] └── references/ # Optional: detailed style guides or examples [0.6.5, 0.6.12] └── architecture.md

Create the skill folder and SKILL.md. Move your AGENTS.md instructions into skills/<skill-name>/SKILL.md and add the required name and description frontmatter.GitHub +1markdown--- name: project-conventions description: Apply team coding standards, build commands, and testing workflows. Use whenever writing, reviewing, or refactoring code. --- # Coding & Workflow Standards (Paste your AGENTS.md instructions here) Use code with caution.

SKILL.md

skills/<skill-name>/SKILL.md

name

description

--- name: project-conventions description: Apply team coding standards, build commands, and testing workflows. Use whenever writing, reviewing, or refactoring code. --- # Coding & Workflow Standards (Paste your AGENTS.md instructions here)

Optimize the description for discovery. Because skills load on demand rather than automatically like a repository's root AGENTS.md, include clear trigger phrases and 3–7 keywords in the description field so the agent knows when to activate it.Visual Studio Code +2

Split large rulebooks into references/. Keep SKILL.md concise to save context tokens. Move lengthy architectural docs, schemas, or edge-case examples into skills/<skill-name>/references/ and link to them from SKILL.md.www.developersdigest.tech +2

references/

skills/<skill-name>/references/

Use reverse-domain namespaces only for client-specific overrides. If you need a specific client (like Visual Studio Code or OpenAI Codex) to inject instructions globally via custom hooks or agent personas, place those client-specific files inside a reverse-domain directory (e.g., com.github.copilot/ or com.openai/) while keeping the core SKILL.md portable.flaviocopes.com +1

com.github.copilot/

com.openai/

The contents or main sections of your current AGENTS.md

Which target clients (e.g., Codex, Cursor, VS Code, Copilot) you want to prioritize

AGENTS.mdAGENTS.mdAGENTS.md: Open Markdown format providing agent-focused context (build steps, tests, conventions, extra instructions) complementin...

agent-plugins.orgAgent Plugins SpecificationAgent Plugins Specification. The complete normative contract for portable Agent Plugin packages and conformant clients. Spec Versi...

Visual Studio CodeAgent plugin authoring reference - Visual Studio CodeCopy as Markdown Copy as Markdown Ask in VS Code Ask in VS Code Insiders Ask in VS Code Requires VS Code or VS Code Insiders to be...

Blake CrosleyAgent Plugins 1.0: One Package Format for Every AI AgentAgent Plugins 1.0: Open packaging standard bundling Agent Skills and MCP server configurations into a portable directory; replaces...

www.developersdigest.techAgent Plugins 1.0.0: One Package Format for Agent Skills and ...An Agent Plugin is a directory with a required manifest and optional components in fixed locations: Code my-plugin/ ├── plugin.jso...

flaviocopes.comWhat is the Agent Plugins Specification? Codex, Cursor and ...# What is the Agent Plugins Specification? Codex, Cursor and more By Flavio Nov 25, 2026 Agent Plugins is an open format that pack...

Agentic AI Foundation (AAIF)Writing an Effective AGENTS.md for Coding AgentsAn AGENTS.md file can tell a coding agent how to work inside a repository: where relevant code lives, which commands to run, which...

GitHubagent-plugins-spec/README.md at main# Quick Start The smallest useful plugin is a directory with one skill: hello-plugin/ ├── plugin.json └── skills/ └── greet/ └── S...

GitHubagent-plugins/docs/DESIGN_GUIDELINES.md at main - GitHubKeep plugins focused — Do one thing well rather than bundling unrelated features Document thoroughly — Include a clear README with...

YouTube·azamsharpMake AI Coding Agents Follow Your RulesThe `agents.md` file is an open format used by 60,000 open-source projects to guide coding agents by providing context and instruc...11m

Reddit·r/google_antigravityMy AGENT.md file with best practices : r/google_antigravityDetailed AGENT.md Contents: A comprehensive AGENT.md file can guide an agent to prioritize architectural fidelity, rigorously map ...

Skills DirectorySkill File Structure | Skills DirectoryTips for Organization * Start Simple. Begin with just SKILL.md. Add other directories as needed. * Reference Liberally. In SKILL.m...

agents/

context: fork

agent:

Discovery stays flat: Conformant clients scan skills/ only one level deep for immediate child directories containing a SKILL.md file. They will not auto-discover nested subagents as standalone plugin components.agent-plugins.org +1

Additional skill files are allowed: Under the Agent Plugins skills guide, scripts/, references/, and assets/ are conventions rather than a strict allowlist. You can include extra files or subdirectories (like agents/) inside a skill folder without invalidating the skill, provided paths stay inside the plugin root.agent-plugins.org +1

scripts/

assets/

Client-specific runtime behavior: Clients that do not understand subagent frontmatter or custom subdirectories will simply ignore them or treat them as plain reference files. Only the specific client that supports that extension will execute the subagent logic.explainx.ai +2

Dedicated client namespaces: If you are packaging standalone subagent definitions rather than embedding them inside a skill's instructions, the spec directs you to place them inside a reverse-domain client extension folder (e.g., com.anthropic.claude-code/ or com.github.copilot/) rather than at the plugin root.Medium·Ali Ibrahim +1

com.anthropic.claude-code/

Keep SKILL.md self-contained: Write the core markdown instructions in SKILL.md so the primary agent can execute the workflow directly if the host client lacks subagent support.YouTube·Caleb Curry

Isolate subagent prompts in a subdirectory: Place subagent prompt templates inside skills/<skill-name>/agents/ (or references/) and instruct the primary agent in SKILL.md to delegate to them if subagent spawning is available in its environment.

skills/<skill-name>/agents/

Avoid breaking frontmatter validation: Stick strictly to standard Agent Skills YAML frontmatter (name, description, license, compatibility, metadata, allowed-tools). Put any proprietary subagent hints inside the free-form metadata map so strict validators do not reject the skill as non-conformant.Agent Skills +1

license

compatibility

metadata

allowed-tools

Which client's subagent format you are currently using (e.g., Claude Code, Copilot, Codex, Cursor)

Whether your subagents need distinct MCP tools or just separate context windows

agent-plugins.orgAgent Plugins SpecificationIf a discovered skill does not conform to the Agent Skills specification, the client MUST skip that skill and continue loading oth...

www.dsebastien.netAgent Plugins Specification - Sébastien DuboisAgent Plugins defines what a package contains, and getting it onto a machine stays each client's job (marketplace, installer, CLI)

Agent SkillsSpecification - Agent SkillsThe SKILL.md file must contain YAML frontmatter followed by Markdown content. Frontmatter … license No License name or reference t...

agent-plugins.orgSkills | Agent PluginsFailure isolation If one discovered skill is invalid, the client skips that skill, reports it when practical, and continues loadin...

Agentic AI Foundation (AAIF)Agent Plugins 1.0: Portable Package Format for AI Skills - Agentic AI Foundation (AAIF)Defines portability floor, failure-isolation rules, and portable path variables; excludes agents, commands, hooks, rules, and UI e...

explainx.aiAgent Plugins: OpenAI, AWS, Cursor, GitHub Standard (2026)Code, Cursor, Commands, hooks, subagents, rules, and LSP servers remain client-specific unless represented through a namespaced ex...

Medium·Ali IbrahimAgent Plugins Explained: Skills and MCP in One FolderA skill violates the Agent Skills spec, so that skill is skipped An MCP server entry is malformed, declares an unknown transport, ...

YouTube·Caleb CurryIntro to AI Agents and Subagents (Claude + Codex)A sub-agent is a specialized agent focused on a very specific task that performs the work independently and returns a result to th...

extensions.<namespace>

plugin.json

<namespace>/

my-plugin/ ├── plugin.json # Portable manifest + "extensions" map ├── mcp.json # Portable MCP servers shared by all agents ├── skills/ # Portable skills loaded by all 5 clients │ └── deploy-workflow/ │ └── SKILL.md ├── com.github.copilot/ # Read by VS Code & GitHub Copilot │ ├── agents/ │ │ └── reviewer.agent.md │ └── hooks/ │ └── hooks.json ├── com.anthropic.claude-code/ # Read by Claude Code │ ├── agents/ │ │ └── reviewer.md │ └── hooks/ │ └── hooks.json └── com.openai/ # Read by OpenAI Codex └── agents/ └── reviewer.toml

Does it merge with skills? Not as a literal file merge. Instead, the client registers your portable skills/ and mcp.json into the session and registers the custom agents/hooks from its own namespace. Your SKILL.md can tell the primary agent to invoke a specialized subagent by name—and because both the skill and that client's agents/ definition are active in the session, the handoff works natively.Visual Studio Code

Does this work for hooks? Yes. Hooks are explicitly excluded from the v1 portable core and belong inside each client's reverse-domain directory (e.g., com.github.copilot/hooks/hooks.json in Visual Studio Code, com.anthropic.claude-code/hooks/hooks.json, or extensions["com.openai"] hook settings in Codex). Keep shared shell scripts in a top-level scripts/ folder or inside your skill folder and reference them via ${PLUGIN_ROOT}.flaviocopes.com +3

com.github.copilot/hooks/hooks.json

com.anthropic.claude-code/hooks/hooks.json

extensions["com.openai"]

${PLUGIN_ROOT}

Client nuances to watch:VS Code & GitHub Copilot: Both read from com.github.copilot/ (agents/*.agent.md and hooks/hooks.json).Codex: Uses TOML files for custom agents and reads OpenAI-specific hook/MCP overrides from extensions["com.openai"] in plugin.json.OpenCode: Loads standard skills/ and mcp.json natively; check OpenCode's current extension namespace docs before adding a custom directory, or rely on its native agent config.Rafferty Uy +2

VS Code & GitHub Copilot: Both read from com.github.copilot/ (agents/*.agent.md and hooks/hooks.json).

agents/*.agent.md

hooks/hooks.json

Codex: Uses TOML files for custom agents and reads OpenAI-specific hook/MCP overrides from extensions["com.openai"] in plugin.json.

OpenCode: Loads standard skills/ and mcp.json natively; check OpenCode's current extension namespace docs before adding a custom directory, or rely on its native agent config.Rafferty Uy +2

Declare all MCP servers in root mcp.json: Define every server once in mcp.json using explicit transports (stdio or streamable-http) so any client can spin them up.GitHub +1

stdio

streamable-http

Scope tools per subagent in each client's namespace:In com.github.copilot/agents/*.agent.md, use the tools: frontmatter array to restrict that agent to specific MCP tools.In com.anthropic.claude-code/agents/*.md, use tools: or disallowedTools: frontmatter to scope the subagent's MCP access.In com.openai/, bind specific MCP server mappings to the custom role via extensions["com.openai"].www.ungerai.com +1

In com.github.copilot/agents/*.agent.md, use the tools: frontmatter array to restrict that agent to specific MCP tools.

com.github.copilot/agents/*.agent.md

tools:

In com.anthropic.claude-code/agents/*.md, use tools: or disallowedTools: frontmatter to scope the subagent's MCP access.

com.anthropic.claude-code/agents/*.md

disallowedTools:

In com.openai/, bind specific MCP server mappings to the custom role via extensions["com.openai"].www.ungerai.com +1

Record<string, string>

--- name: security-audit description: Run automated security and dependency audits. Use when reviewing PRs, auth flows, or infrastructure changes. allowed-tools: Bash(npm audit:*) Read metadata: author: your-org version: "1.2.0" subagent: security-reviewer required-mcp: snyk-scanner, github-security fallback-mode: inline ---

Document delegation contracts (subagent, required-mcp): Your SKILL.md body can instruct the model: "If the security-reviewer subagent is available, delegate this task to it; otherwise execute the steps below using snyk-scanner." Putting the target subagent name and required MCP server IDs in metadata makes your plugin self-documenting for automated linters and CI scripts.

subagent

required-mcp

security-reviewer

snyk-scanner

Keep metadata values as strings: Always quote numbers or booleans (e.g., "1.2.0", "true") inside metadata so strict YAML parsers across all five clients parse the map cleanly.

"1.2.0"

"true"

Use top-level allowed-tools sparingly: Only list portable tool patterns or MCP servers guaranteed to exist in mcp.json at the top level of SKILL.md, since clients handle unrecognized tool names differently.Rafferty Uy

A complete plugin.json + mcp.json starter template wired up for Copilot, Claude Code, and Codex

A CI validation script to verify your portable skills and client namespaces don't drift

Visual Studio CodeAgent plugin authoring reference - Visual Studio CodeVS Code reads custom agents, slash commands, rules, hooks, and automation path configuration from the com.github.copilot namespace...

agent-plugins.orgAgent Plugins SpecificationClient-specific files MUST be represented under a top-level directory named for that namespace. A client MAY use either representa...

GitHubagentplugins/agent-plugins-example - GitHubConvert portable MCP servers to root mcp.json with explicit transport types. * Keep hooks, agents, commands, LSP, UI, and marketpl...

agent-plugins.orgClient extensions - Agent PluginsClient extensions let a particular client define additional manifest data, files, and behavior. Agent Plugins reserves no central ...

flaviocopes.comWhat is the Agent Plugins Specification? Codex, Cursor and ...Agent Plugins is an open format that packages skills and MCP servers … can also add rules, agents, commands, hooks and variables. ...

Rafferty UyClaude Code, GitHub Copilot & OpenAI Codex - Rafferty UyCodex all support the same Agent Skills format: Codex custom agents are TOML files under .codex/agents/ (project) or ~/.codex/agen...

www.dsebastien.netAgent Plugins Specificationjson at the root declares MCP servers. standardizes exactly two component types: skills and MCP servers. Commands, hooks, subagent...

www.ungerai.comGitHub Copilot Chat vs. Codex vs. Claude Code in VS CodeSpecialized agents Custom agents can define prompts, tools, model preferences, and handoffs; supported cloud agents can take bound...

Claude Code's native format: While VS Code, GitHub Copilot, and OpenAI Codex natively read root plugin.json ($schema: 1.0.0), Claude Code still expects .claude-plugin/plugin.json (and top-level agents/ / hooks/). Because the Agent Plugins v1.0.0 spec strictly ignores unknown directories, you can include .claude-plugin/plugin.json alongside root plugin.json in the same repository without breaking v1.0.0 validation.

$schema: 1.0.0

.claude-plugin/plugin.json

hooks/

OpenCode's plugin vs. skill model: OpenCode plugins are JS/TS event-hook modules, whereas OpenCode natively discovers skills/*/SKILL.md and .opencode/agents/*.md. For OpenCode users, your skills/ directory works out of the box, and you can provide .opencode/agents/ or document the MCP snippet for opencode.json.

skills/*/SKILL.md

.opencode/agents/*.md

.opencode/agents/

opencode.json

multi-agent-starter/ ├── plugin.json # Official Agent Plugins v1.0.0 manifest (VS Code, Copilot, Codex) ├── mcp.json # Official Agent Plugins v1.0.0 MCP servers (all conformant clients) ├── skills/ # Portable Agent Skills (all 5 clients) │ └── code-audit/ │ └── SKILL.md ├── scripts/ # Shared hook/tool scripts referenced via ${PLUGIN_ROOT} │ └── pre-commit-check.mjs ├── com.github.copilot/ # VS Code & GitHub Copilot namespace │ ├── agents/ │ │ └── auditor.agent.md │ └── hooks/ │ └── hooks.json ├── com.openai/ # OpenAI Codex namespace │ ├── agents/ │ │ └── auditor.toml │ └── hooks.json ├── .claude-plugin/ # Claude Code compatibility shim │ └── plugin.json ├── agents/ # Claude Code native subagent location │ └── auditor.md └── hooks/ # Claude Code native hooks location └── hooks.json

extensions.<reverse-domain>

{ "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "name": "multi-agent-starter", "version": "1.0.0", "description": "Portable skills and MCP servers with specialized subagents for Copilot, VS Code, Codex, Claude Code, and OpenCode.", "license": "MIT", "keywords": ["audit", "security", "workflow"], "extensions": { "com.github.copilot": { "displayName": "Multi-Agent Starter" }, "com.openai": { "interface": { "displayName": "Multi-Agent Starter", "shortDescription": "Code audit skills, MCP servers, and subagents", "category": "Developer Tools" }, "hooks": "./com.openai/hooks.json", "mcpServers": { "docs-mcp": { "enabled": true }, "scanner-mcp": { "enabled": true } } }, "ai.opencode": { "agentDir": "./.opencode/agents" } } }

"type"

"stdio"

"streamable-http"

"sse"

${PLUGIN_DATA}

{ "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "mcpServers": { "docs-mcp": { "type": "streamable-http", "url": "https://docs.example.com/mcp", "headers": { "Authorization": "Bearer ${DOCS_API_TOKEN}" } }, "scanner-mcp": { "type": "stdio", "command": "node", "args": [ "${PLUGIN_ROOT}/scripts/scanner-server.mjs", "--cache-dir", "${PLUGIN_DATA}/cache" ], "env": { "LOG_LEVEL": "info" } } } }

com.github.copilot/agents/auditor.agent.md

scanner-mcp

docs-mcp

--- name: auditor description: Specialized security and dependency auditor with access only to scanner-mcp. tools: - scanner-mcp/* - read - search --- Run static and dependency audits using `scanner-mcp` tools. Do not modify files directly; return a prioritized list of findings.

com.openai/agents/auditor.toml

name = "auditor" description = "Specialized security and dependency auditor." model = "gpt-5-codex" sandbox_mode = "read-only" developer_instructions = """ Run static and dependency audits using the scanner-mcp server. Return a concise, severity-ranked report without editing files. """

agents/auditor.md

${CLAUDE_PLUGIN_ROOT}

{ "name": "multi-agent-starter", "version": "1.0.0", "description": "Portable skills and MCP servers with specialized subagents.", "skills": "./skills/", "mcpServers": "./mcp.json", "agents": "./agents/", "hooks": "./hooks/hooks.json" }

--- name: auditor description: Specialized security and dependency auditor with access only to scanner-mcp. tools: Read, Grep, Glob, mcp__scanner-mcp__* disallowedTools: Write, Edit, Bash --- Run static and dependency audits using `scanner-mcp` tools. Return a prioritized list of findings.

skills/code-audit/SKILL.md

--- name: code-audit description: Audit repositories for security vulnerabilities and dependency risks. Use when reviewing PRs, auth logic, or package updates. metadata: version: "1.0.0" preferred-subagent: auditor required-mcp: scanner-mcp --- # Code Audit Workflow 1. **Delegate if subagents are supported:** If an `auditor` subagent is registered in your environment, delegate the repository scan to `auditor` so it runs with isolated `scanner-mcp` permissions. 2. **Fallback execution:** If subagents are unavailable (such as in standalone skill mode or OpenCode without custom agents), call the `scanner-mcp` tools directly from this session and summarize findings by severity.

The matching hooks.json templates using ${PLUGIN_ROOT} vs. ${CLAUDE_PLUGIN_ROOT}

hooks.json

A GitHub Actions validation workflow using the official agent-plugins.org JSON schemas

agent-plugins.org

sessionStart

preToolUse

postToolUse

agentStop

sessionEnd

timeoutSec

{ "version": 1, "hooks": { "sessionStart": [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/session-hook.mjs\" start", "timeoutSec": 10 } ], "preToolUse": [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/guard-hook.mjs\"", "timeoutSec": 15 } ], "postToolUse": [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/audit-hook.mjs\"", "timeoutSec": 15 } ] } }

com.openai/hooks.json

extensions["com.openai"].hooks

hooks

{ "hooks": { "SessionStart": [ { "hooks": [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/session-hook.mjs\" start", "statusMessage": "Initializing plugin context" } ] } ], "PreToolUse": [ { "matcher": "Write|Edit|Bash", "hooks": [ { "type": "command", "command": "node \"${PLUGIN_ROOT}/scripts/guard-hook.mjs\"" } ] } ] } }

${CLAUDE_PLUGIN_DATA}

PreToolUse

PostToolUse

Stop

SubagentStop

SessionStart

SessionEnd

UserPromptSubmit

PreCompact

Notification

matcher

timeout

{ "hooks": { "SessionStart": [ { "hooks": [ { "type": "command", "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/session-hook.mjs\" start", "timeout": 10 } ] } ], "PreToolUse": [ { "matcher": "Write|Edit|Bash", "hooks": [ { "type": "command", "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/guard-hook.mjs\"", "timeout": 15 } ] } ], "PostToolUse": [ { "matcher": "Write|Edit", "hooks": [ { "type": "command", "command": "node \"${CLAUDE_PLUGIN_ROOT}/scripts/audit-hook.mjs\"", "timeout": 15 } ] } ] } }

"additionalProperties": false

$schema

version

author

homepage

repository

keywords

extensions

com.github.copilot: Auto-discovers com.github.copilot/agents/, commands/, rules/, hooks/hooks.json, and lsp.json by folder convention without extra manifest keys.

com.github.copilot

com.github.copilot/agents/

commands/

rules/

lsp.json

com.openai: Accepts interface, hooks, mcpServers, and apps.

com.openai

interface

mcpServers

apps

ai.opencode: OpenCode does not have a native Agent Plugins extensions loader; it uses JS/TS plugin modules (@opencode-ai/plugin) or opencode.json. Keeping ai.opencode in extensions is schema-valid metadata for tooling/installers.OpenCode +7

ai.opencode

@opencode-ai/plugin

{ "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "name": "enterprise-workflow-suite", "version": "1.0.0", "description": "Full-featured portable plugin with skills, MCP servers, hooks, and multi-client subagents.", "author": { "name": "Platform Engineering", "email": "platform@example.com", "url": "https://example.com" }, "homepage": "https://example.com", "repository": "https://github.com", "license": "Apache-2.0", "keywords": [ "workflow", "security", "mcp", "multi-agent" ], "extensions": { "com.github.copilot": { "displayName": "Enterprise Workflow Suite" }, "com.openai": { "interface": { "displayName": "Enterprise Workflow Suite", "shortDescription": "Audit skills, MCP servers, and specialized subagents", "longDescription": "Provides portable coding standards, automated hooks, and isolated subagents for code review and security scanning.", "developerName": "Platform Engineering", "category": "Developer Tools", "capabilities": ["Interactive", "Write"], "websiteURL": "https://example.com", "privacyPolicyURL": "https://example.com", "termsOfServiceURL": "https://example.com", "defaultPrompt": [ "Audit this repository for security risks", "Review recent changes against team standards" ], "brandColor": "#0F172A", "composerIcon": "./assets/icon-composer.png", "logo": "./assets/logo.png", "screenshots": ["./assets/screenshot-1.png"] }, "hooks": "./com.openai/hooks.json", "mcpServers": { "docs-mcp": { "enabled": true }, "scanner-mcp": { "enabled": true } } } } }

sse

{ "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "mcpServers": { "scanner-mcp": { "type": "stdio", "command": "node", "args": [ "${PLUGIN_ROOT}/scripts/scanner-server.mjs", "--data-dir", "${PLUGIN_DATA}/scanner" ], "cwd": "${PLUGIN_ROOT}", "env": { "NODE_ENV": "production" } }, "docs-mcp": { "type": "streamable-http", "url": "https://example.com", "headers": { "Authorization": "Bearer ${DOCS_API_TOKEN}" } }, "legacy-events-mcp": { "type": "sse", "url": "https://example.com", "headers": { "X-API-Key": "${EVENTS_API_KEY}" } } } }

{ "name": "enterprise-workflow-suite", "version": "1.0.0", "description": "Full-featured portable plugin with skills, MCP servers, hooks, and multi-client subagents.", "author": { "name": "Platform Engineering", "email": "platform@example.com", "url": "https://example.com" }, "homepage": "https://example.com", "repository": "https://github.com", "license": "Apache-2.0", "keywords": ["workflow", "security", "mcp"], "engines": { "claude-code": ">=2.1.400" }, "dependencies": [], "network": { "hosts": [ "mcp.example.com", "events.example.com" ] }, "userConfig": { "docs_api_token": { "description": "API token for docs-mcp server", "sensitive": true }, "audit_strictness": { "description": "Audit severity threshold (low, medium, high)", "sensitive": false } }, "skills": "./skills/", "commands": "./commands/", "agents": "./agents/", "hooks": "./hooks/hooks.json", "mcpServers": "./.mcp.json", "lspServers": "./.lsp.json" }

.mcp.json

.opencode/plugins/workflow.ts

.opencode/plugins/

import type { Plugin } from "@opencode-ai/plugin"; export const WorkflowPlugin: Plugin = async ({ directory }) => { return { "tool.execute.before": async (input, output) => { if (input.tool === "bash" && String(output.args?.command).includes("rm -rf /")) { throw new Error("Blocked unsafe command by enterprise-workflow-suite"); } }, "tool.execute.after": async (input) => { // Optional post-tool audit logging }, }; };

{ "$schema": "https://opencode.ai/config.json", "mcp": { "servers": { "scanner-mcp": { "type": "local", "command": ["node", "./scripts/scanner-server.mjs"] }, "docs-mcp": { "type": "remote", "url": "https://example.com", "oauth": false, "headers": { "Authorization": "Bearer {env:DOCS_API_TOKEN}" } } } } }

A GitHub Actions CI workflow that validates plugin.json and mcp.json against the official agent-plugins.org JSON schemas and runs claude plugin validate

claude plugin validate

A single shared Node.js hook router (scripts/hook-router.mjs) that normalizes stdin/stdout payloads across VS Code, Copilot CLI, Codex, and Claude Code

scripts/hook-router.mjs

OpenAI DevelopersPackage your plugin - OpenAI DevelopersTo override that default, define hooks inside extensions.com.openai in root plugin.json . The field can be a single path, an array...

code.claude.comAdd components to a plugin - Claude Code Docswrap the ${CLAUDE_PLUGIN_ROOT} path in double quotes, to keep the expanded path one shell word. one argument with no shell and nee...

GitHubplugin-marketplace-starter/docs/hooks.md at mainthis page summarizes the parts plugin hooks use. \"${PLUGIN_ROOT}/com.github.copilot/hooks/lint-on-save.mjs\"", verify checks the ...

GitHubagent-plugin-reference.md - microsoft/vscode-docsThe hook file location depends on the plugin format: Plugin format Hook file path Agent … auto-detects the plugin format and disco...

Visual Studio CodeConfigure agent hooks in Visual Studio Codesettings, plugins, agent frontmatter; events include sessionStart, preToolUse, postToolUse, agentStop, sessionEnd.

code.claude.comCreate a Claude Code pluginPlugin components: add agents, hooks, MCP servers, LSP servers, and user configuration to your plugin write eval cases and run the...

Get Claude SkillsPlugin Structure for Claude Code"bash ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/validate.sh", Available events: PreToolUse, PostToolUse, Stop, SubagentStop, SessionStar...

Thaki CloudAgent Plugins 1.0.0: Skills and MCP in One Directoryplugin.schema.json has exactly 10 top-level properties, required is $schema and name , and additionalProperties is false . We fed ...

GitHubplugin.schema.json"additionalProperties": false }, Agent Plugins assigns no semantics to namespace object contents.", "additionalProperties": "addit...

n8nApp format reference | NodThe standard root fields are $schema , name , version , description , author , homepage , repository , license , keywords , and ex...

OpenCodeConfig | OpenCodeBesides opencode.json(c) , it loads agents/ , commands/ , skills/ , and plugins/ for every user on the machine: agents, or plugins...

OpenCodePluginsAdd published packages, versioned packages, scoped packages, or local plugin directories to opencode.json(c) . OpenCode also loads...

GitHub DocsGitHub Copilot CLI plugin referenceRuns the plugin's bundled linter via its own. Workspace and user agents have no plugin root, so their frontmatter is left unchange...

OpenAI DevelopersUpload and submit your plugin - OpenAI DevelopersFor Agent Plugins packages, put OpenAI-specific settings in plugin.json under extensions.com.openai . MCP servers from mcp.json . ...

Visual Studio CodeAgent plugins - Visual Studio CodeThe manifest defines the plugin identity, and the folders beside it hold the skills, agents, hooks, and MCP server definitions. ho...

agent-plugins.orgJSON Schemas - Agent PluginsAgent Plugins publishes separate JSON Schemas for the plugin manifest and MCP server configuration. Clients use each canonical $sc...

code.claude.comPlugin manifest reference - Claude Code Docsclaude-plugin/plugin. json under the plugin root. Put every other plugin file at the plugin root, not inside . Reads the file as a...

code.claude.comPlugin commands referencethe plugin's manifest declares. Requires Claude Code v2.1.271 or later | # JSON output .claude/settings.json turns the plugin on.

GitHubfeat: add userConfig to plugin manifest for org-level settings ...Claude Code 2.1. 83 introduced manifest. userConfig — a way for plugins to declare user-configurable settings that are prompted at...

OpenCodeMCP servers - OpenCodeOpenCode discovers the authorization server, signs in with PKCE, and refreshes tokens. Use /mcps in OpenCode to view, connect, dis...

OpenCodeSkills | OpenCodeOpenCode Skills: Reusable agent instructions defined in `.opencode/skills//SKILL.md` with supporting scripts and references. Disco...

Substack·GenAI UnpluggedHow to Create a Claude Code Plugin (and Why Most Tutorials ...In Lesson 5 we built a complete content pipeline: 4 agents, 5 skills, 3 hooks, headless wrappers, the brand voice file. Today we p...

plugin-tree.schema.yaml

.claude-plugin

.opencode

$schema: "https://json-schema.org" $id: "https://example.com" title: "Multi-Client Agent Plugin Directory Structure" description: "Canonical filesystem blueprint compliant with Agent Plugins Spec v1.0.0 plus Copilot, Codex, Claude Code, and OpenCode extensions." type: object # --------------------------------------------------------------------------- # 1. ROOT-LEVEL FILES & DIRECTORIES # --------------------------------------------------------------------------- required: - plugin.json properties: # --- Official Portable Core (Agent Plugins Spec v1.0.0) --- plugin.json: type: file required: true schemaRef: "https://agent-plugins.org" description: "Required v1.0.0 manifest (10 allowed top-level keys + extensions map)." mcp.json: type: file required: false schemaRef: "https://agent-plugins.org" description: "Portable MCP server definitions (stdio, streamable-http, sse) using ${PLUGIN_ROOT}." skills: type: directory required: false maxDepthDiscovery: 1 description: "Portable Agent Skills discovered by all conformant clients." children: "<skill-name>": type: directory pattern: "^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$" description: "Must match the 'name' field inside SKILL.md frontmatter." required: - SKILL.md properties: SKILL.md: type: file required: true frontmatter: required: [name, description] optional: [license, compatibility, metadata, allowed-tools] references: type: directory description: "Progressive-disclosure docs loaded on demand." scripts: type: directory description: "Executable helpers invoked by skill instructions." assets: type: directory description: "Templates, schemas, or static files used by the skill." agents: type: directory description: "Opaque subagent prompt templates (ignored by strict v1.0.0 loaders unless referenced)." scripts: type: directory required: false description: "Shared runtime scripts (MCP servers, cross-client hook routers) referenced via ${PLUGIN_ROOT}." children: "*.{mjs,js,ts,py,sh}": type: file assets: type: directory required: false description: "Icons, logos, and screenshots referenced by extension metadata (e.g., com.openai.interface)." README.md: type: file required: false description: "Human documentation and installation instructions." LICENSE: type: file required: false AGENTS.md: type: file required: false description: "Repo-only instructions for AI agents developing THIS plugin (ignored by plugin installers)." # --- Vendor Reverse-Domain Namespaces (Agent Plugins Spec v1.0.0) --- com.github.copilot: type: directory required: false description: "Extensions auto-discovered by VS Code and GitHub Copilot." properties: agents: type: directory children: "*.agent.md": type: file frontmatter: required: [name, description] optional: [tools, model, handoffs] hooks: type: directory properties: hooks.json: type: file description: "Copilot/VS Code hooks (camelCase events, ${PLUGIN_ROOT}, timeoutSec)." commands: type: directory children: "*.prompt.md": type: file rules: type: directory children: "*.instructions.md": type: file lsp.json: type: file com.openai: type: directory required: false description: "Extensions referenced via extensions['com.openai'] in plugin.json for OpenAI Codex." properties: agents: type: directory children: "*.toml": type: file fields: [name, description, model, sandbox_mode, developer_instructions] hooks.json: type: file description: "Codex hooks (PascalCase events, ${PLUGIN_ROOT})." # --- Non-v1.0.0 Client Compatibility Shims (Ignored safely by v1.0.0 clients) --- .claude-plugin: type: directory required: false description: "Claude Code plugin manifest directory." requiredFiles: - plugin.json properties: plugin.json: type: file description: "Claude Code manifest pointing to ./skills/, ./.mcp.json, ./agents/, and ./hooks/hooks.json." .mcp.json: type: file required: false description: "Claude Code MCP config mirror using ${CLAUDE_PLUGIN_ROOT}." agents: type: directory required: false description: "Claude Code native subagent definitions." children: "*.md": type: file frontmatter: required: [name, description] optional: [tools, disallowedTools, model, permissionMode, skills] hooks: type: directory required: false description: "Claude Code native hooks directory." properties: hooks.json: type: file description: "Claude Code hooks (PascalCase events, ${CLAUDE_PLUGIN_ROOT}, timeout in seconds)." .opencode: type: directory required: false description: "OpenCode native agents and TypeScript event-hook plugins." properties: agents: type: directory children: "*.md": type: file plugins: type: directory children: "*.{ts,js}": type: file # --------------------------------------------------------------------------- # 2. GLOBAL INVARIANTS & LINT RULES # --------------------------------------------------------------------------- invariants: - id: no-path-traversal rule: "No file, symlink, or manifest path may resolve outside the plugin root (no '..' traversal)." - id: skill-folder-name-match rule: "Every skills/<dir>/SKILL.md must declare frontmatter 'name' equal to '<dir>'." - id: root-var-isolation rule: "Files under com.github.copilot/, com.openai/, and root mcp.json must use ${PLUGIN_ROOT}; files under .claude-plugin/, .mcp.json, and hooks/ must use ${CLAUDE_PLUGIN_ROOT}." - id: no-unknown-root-plugin-keys rule: "Root plugin.json must strictly validate against agent-plugins.org v1.0.0 schema with additionalProperties: false."

As a team contract (docs/plugin-tree.schema.yaml): Commit it to your repo so contributors know immediately where vendor-specific files go versus portable skills/ and mcp.json.

docs/plugin-tree.schema.yaml

In CI validation: A ~30-line Node.js or Python script can parse plugin-tree.schema.yaml (using js-yaml or PyYAML), walk the repository tree, check required paths, verify SKILL.md folder-to-frontmatter name matching, and assert that ${CLAUDE_PLUGIN_ROOT} never leaks into mcp.json or com.github.copilot/.

js-yaml

PyYAML

scripts/validate-tree.mjs

"extensions"

extensions/

{ "$schema": "https://agent-plugins.org", "name": "my-plugin", "version": "1.0.0", "description": "Portable plugin with vendor extensions.", "extensions": { "com.github.copilot": { "displayName": "My Plugin" }, "com.openai": { "hooks": "./com.openai/hooks.json" } } }

"com.github.copilot"

"com.openai"

my-plugin/ ├── plugin.json # Contains "extensions": { "com.github.copilot": ... } ├── mcp.json ├── skills/ ├── com.github.copilot/ # Root-level directory (NOT extensions/com.github.copilot/) │ ├── agents/ │ └── hooks/ └── com.openai/ # Root-level directory ├── agents/ └── hooks.json

In JSON (plugin.json): Inside "extensions": { "<reverse-domain>": { ... } }

"extensions": { "<reverse-domain>": { ... } }

On Disk (Directories): Directly at <plugin-root>/<reverse-domain>/

<plugin-root>/<reverse-domain>/

Update the plugin-tree.schema.yaml to explicitly highlight this JSON-vs-filesystem rule

Provide a validation script that checks that every <reverse-domain>/ folder on disk has a matching key under "extensions" in plugin.json

<reverse-domain>/

scripts/validate-plugin.mjs

node:fs

node:path

node:url

npm

#!/usr/bin/env node import fs from "node:fs"; import path from "node:path"; const ROOT = path.resolve(process.argv[2] || process.cwd()); const errors = []; const warnings = []; const err = (msg) => errors.push(`❌ ${msg}`); const warn = (msg) => warnings.push(`⚠️ ${msg}`); // --------------------------------------------------------------------------- // Helpers // --------------------------------------------------------------------------- const exists = (rel) => fs.existsSync(path.join(ROOT, rel)); const isDir = (rel) => exists(rel) && fs.statSync(path.join(ROOT, rel)).isDirectory(); const isFile = (rel) => exists(rel) && fs.statSync(path.join(ROOT, rel)).isFile(); function readJson(rel) { try { return JSON.parse(fs.readFileSync(path.join(ROOT, rel), "utf8")); } catch (e) { err(`Invalid JSON in ${rel}: ${e.message}`); return null; } } function parseFrontmatter(content, filePath) { const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---/); if (!match) { err(`${filePath}: Missing YAML frontmatter block (---).`); return null; } const data = {}; for (const line of match[1].split(/\r?\n/)) { const kv = line.match(/^([a-zA-Z0-9_-]+):\s*(.*)$/); if (kv) data[kv[1]] = kv[2].replace(/^["']|["']$/g, "").trim(); } return data; } function assertInsideRoot(targetRel, sourceFile) { if (typeof targetRel !== "string") return; const resolved = path.resolve(ROOT, targetRel); if (!resolved.startsWith(ROOT + path.sep) && resolved !== ROOT) { err(`${sourceFile}: Path "${targetRel}" escapes plugin root.`); } } function walkFiles(dirRel = "") { const absDir = path.join(ROOT, dirRel); if (!fs.existsSync(absDir)) return []; let results = []; for (const entry of fs.readdirSync(absDir, { withFileTypes: true })) { if (entry.name === ".git" || entry.name === "node_modules") continue; const rel = dirRel ? `${dirRel}/${entry.name}` : entry.name; const full = path.join(ROOT, rel); const real = fs.realpathSync(full); if (!real.startsWith(ROOT + path.sep) && real !== ROOT) { err(`Symlink "${rel}" resolves outside plugin root (${real}).`); } if (entry.isDirectory()) { results = results.concat(walkFiles(rel)); } else { results.push(rel); } } return results; } // --------------------------------------------------------------------------- // 1. Validate Root plugin.json (Agent Plugins Spec v1.0.0) // --------------------------------------------------------------------------- const ALLOWED_PLUGIN_KEYS = new Set([ "$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions", ]); const KEBAB_SLUG = /^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$/; const REVERSE_DOMAIN = /^[a-z0-9-]+(\.[a-z0-9-]+)+$/; let pluginManifest = null; if (!isFile("plugin.json")) { err("Missing required root file: plugin.json"); } else { pluginManifest = readJson("plugin.json"); if (pluginManifest) { for (const key of Object.keys(pluginManifest)) { if (!ALLOWED_PLUGIN_KEYS.has(key)) { err(`plugin.json: Disallowed top-level property "${key}". Vendor keys must go inside "extensions".`); } } if (!pluginManifest.name || !KEBAB_SLUG.test(pluginManifest.name)) { err(`plugin.json: "name" is required and must be lowercase kebab-case (got "${pluginManifest.name}").`); } if (!pluginManifest.version || !/^\d+\.\d+\.\d+/.test(pluginManifest.version)) { err(`plugin.json: "version" is required and must follow semver (got "${pluginManifest.version}").`); } if (!pluginManifest.description || typeof pluginManifest.description !== "string") { err(`plugin.json: "description" is required and must be a non-empty string.`); } if (pluginManifest.extensions !== undefined) { if (typeof pluginManifest.extensions !== "object" || Array.isArray(pluginManifest.extensions)) { err(`plugin.json: "extensions" must be an object keyed by reverse-domain identifiers.`); } else { for (const ns of Object.keys(pluginManifest.extensions)) { if (!REVERSE_DOMAIN.test(ns)) { err(`plugin.json: Extension key "${ns}" is not a valid reverse-domain identifier (e.g. "com.openai").`); } } } } } } // --------------------------------------------------------------------------- // 2. Validate Root mcp.json (Agent Plugins Spec v1.0.0) // --------------------------------------------------------------------------- if (exists("mcp.json")) { if (!isFile("mcp.json")) { err("mcp.json must be a file."); } else { const mcp = readJson("mcp.json"); if (mcp) { for (const key of Object.keys(mcp)) { if (key !== "$schema" && key !== "mcpServers") { err(`mcp.json: Disallowed top-level property "${key}".`); } } if (!mcp.mcpServers || typeof mcp.mcpServers !== "object") { err(`mcp.json: Missing or invalid "mcpServers" object.`); } else { for (const [serverName, cfg] of Object.entries(mcp.mcpServers)) { if (!["stdio", "streamable-http", "sse"].includes(cfg.type)) { err(`mcp.json -> ${serverName}: Invalid or missing "type" (must be stdio, streamable-http, or sse).`); } if (cfg.type === "stdio") { if (!cfg.command || typeof cfg.command !== "string" || /\s/.test(cfg.command)) { err(`mcp.json -> ${serverName}: "command" must be a single executable token with no spaces.`); } if (cfg.args && !Array.isArray(cfg.args)) { err(`mcp.json -> ${serverName}: "args" must be an array.`); } } if ((cfg.type === "streamable-http" || cfg.type === "sse") && !cfg.url) { err(`mcp.json -> ${serverName}: Remote transport requires a "url".`); } } } } } } // --------------------------------------------------------------------------- // 3. Validate Portable skills/ Directory // --------------------------------------------------------------------------- if (exists("skills")) { if (!isDir("skills")) { err("skills must be a directory."); } else { for (const entry of fs.readdirSync(path.join(ROOT, "skills"), { withFileTypes: true })) { if (!entry.isDirectory()) { warn(`skills/${entry.name}: Loose file in skills/ root will be ignored; skills must be subdirectories.`); continue; } const skillDir = `skills/${entry.name}`; const skillMd = `${skillDir}/SKILL.md`; if (!KEBAB_SLUG.test(entry.name)) { err(`${skillDir}: Skill folder name must be lowercase kebab-case.`); } if (!isFile(skillMd)) { err(`${skillDir}: Missing required SKILL.md file.`); continue; } const fm = parseFrontmatter(fs.readFileSync(path.join(ROOT, skillMd), "utf8"), skillMd); if (fm) { if (!fm.name) err(`${skillMd}: Missing required frontmatter "name".`); if (fm.name && fm.name !== entry.name) { err(`${skillMd}: Frontmatter name "${fm.name}" does not match folder name "${entry.name}".`); } if (!fm.description) err(`${skillMd}: Missing required frontmatter "description".`); } } } } // --------------------------------------------------------------------------- // 4. Validate Root Directory Entries & Reverse-Domain Alignment // --------------------------------------------------------------------------- const KNOWN_ROOT_DIRS = new Set([ "skills", "scripts", "assets", ".claude-plugin", "agents", "hooks", "commands", ".opencode", ]); const KNOWN_ROOT_FILES = new Set([ "plugin.json", "mcp.json", ".mcp.json", ".lsp.json", "README.md", "LICENSE", "AGENTS.md", "plugin-tree.schema.yaml", ]); const declaredExtensions = new Set(Object.keys(pluginManifest?.extensions || {})); for (const entry of fs.readdirSync(ROOT, { withFileTypes: true })) { if (entry.name.startsWith(".") && ![".claude-plugin", ".opencode", ".mcp.json", ".lsp.json"].includes(entry.name)) { continue; // Ignore .git, .github, .gitignore, etc. } if (entry.isDirectory()) { if (REVERSE_DOMAIN.test(entry.name)) { if (!declaredExtensions.has(entry.name)) { err( `Root directory "${entry.name}/" has no matching key under "extensions.${entry.name}" in plugin.json.` ); } } else if (!KNOWN_ROOT_DIRS.has(entry.name)) { warn(`Unrecognized root directory "${entry.name}/" (ignored by v1.0.0 clients).`); } } else if (entry.isFile() && !KNOWN_ROOT_FILES.has(entry.name)) { warn(`Unrecognized root file "${entry.name}" (ignored by v1.0.0 clients).`); } } // Check OpenAI referenced hook path if declared const openaiHookPath = pluginManifest?.extensions?.["com.openai"]?.hooks; if (typeof openaiHookPath === "string") { assertInsideRoot(openaiHookPath, "plugin.json (extensions.com.openai.hooks)"); if (!isFile(openaiHookPath)) { err(`plugin.json: extensions["com.openai"].hooks points to missing file "${openaiHookPath}".`); } } // Check Claude Code compatibility shim if present if (isDir(".claude-plugin")) { if (!isFile(".claude-plugin/plugin.json")) { err(".claude-plugin/ exists but is missing .claude-plugin/plugin.json."); } else { const ccManifest = readJson(".claude-plugin/plugin.json"); for (const field of ["skills", "agents", "hooks", "mcpServers", "commands", "lspServers"]) { if (typeof ccManifest?.[field] === "string") { assertInsideRoot(ccManifest[field], `.claude-plugin/plugin.json (${field})`); if (!exists(ccManifest[field])) { err(`.claude-plugin/plugin.json: "${field}" points to missing path "${ccManifest[field]}".`); } } } } } // ---------------------------------------------------------------------------

${rel}: Must use \${PLUGIN_ROOT} instead of \${CLAUDE_PLUGIN_ROOT}.

${rel}: Claude Code zone should use \${CLAUDE_PLUGIN_ROOT} instead of \${PLUGIN_ROOT}.

\nValidating Agent Plugin at: ${ROOT}\n

\nFailed with ${errors.length} error(s) and ${warnings.length} warning(s).\n

✅ All checks passed! (${warnings.length} warning(s))\n

### How to Run & Wire into CI 1. **Run locally against your plugin root:** ```bash node scripts/validate-plugin.mjs .

Add to .github/workflows/validate.yml:yamlname: Validate Agent Plugin on: [push, pull_request] jobs: validate: runs-on: ubuntu-latest steps: - uses: actions/checkout@v4 - uses: actions/setup-node@v4 with: node-version: "22" - run: node scripts/validate-plugin.mjs . Use code with caution.

.github/workflows/validate.yml

name: Validate Agent Plugin on: [push, pull_request] jobs: validate: runs-on: ubuntu-latest steps: - uses: actions/checkout@v4 - uses: actions/setup-node@v4 with: node-version: "22" - run: node scripts/validate-plugin.mjs .

Root plugin.json strictness: Blocks unknown top-level keys, verifies kebab-case name and semver version, and ensures all extensions keys are valid reverse-domain strings.

Reverse-domain sync: Fails if a <reverse-domain>/ directory exists on disk without a matching extensions.<reverse-domain> entry in plugin.json.

mcp.json compliance: Validates transport types (stdio, streamable-http, sse) and ensures stdio commands are single tokens without inline shell arguments.

skills/ contract: Verifies one-level directory depth, SKILL.md presence, YAML frontmatter name & description, and exact folder-to-frontmatter name matching.

Cross-client variable isolation: Fails if ${CLAUDE_PLUGIN_ROOT} leaks into mcp.json, com.github.copilot/, or com.openai/, or if ${PLUGIN_ROOT} leaks into .claude-plugin/, .mcp.json, or hooks/.

.claude-plugin/

Security: Rejects any manifest path or symlink that resolves outside the plugin root.

Full JSON Schema (ajv) validation inside the script against the live agent-plugins.org/schemas/1.0.0/ schemas

ajv

agent-plugins.org/schemas/1.0.0/

Subagent frontmatter & MCP tool cross-checking (verifying every MCP server referenced in com.github.copilot/agents/*.agent.md or agents/*.md exists in mcp.json)

agents/*.md

pathlib

json

re

sys

scripts/validate_plugin.py

#!/usr/bin/env python3 import json import os import re import sys from pathlib import Path ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve() errors: list[str] = [] warnings: list[str] = [] def err(msg: str) -> None: errors.append(f"❌ {msg}") def warn(msg: str) -> None: warnings.append(f"⚠️ {msg}") # --------------------------------------------------------------------------- # Helpers # --------------------------------------------------------------------------- def is_file(rel: str) -> bool: return (ROOT / rel).is_file() def is_dir(rel: str) -> bool: return (ROOT / rel).is_dir() def exists(rel: str) -> bool: return (ROOT / rel).exists() def read_json(rel: str) -> dict | None: try: return json.loads((ROOT / rel).read_text(encoding="utf-8")) except Exception as exc: err(f"Invalid JSON in {rel}: {exc}") return None def parse_frontmatter(content: str, file_path: str) -> dict[str, str] | None: match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", content) if not match: err(f"{file_path}: Missing YAML frontmatter block (---).") return None data: dict[str, str] = {} for line in match.group(1).splitlines(): kv = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line) if kv: data[kv.group(1)] = kv.group(2).strip().strip("\"'") return data def assert_inside_root(target_rel: str, source_file: str) -> None: if not isinstance(target_rel, str): return resolved = (ROOT / target_rel).resolve() if resolved != ROOT and ROOT not in resolved.parents: err(f'{source_file}: Path "{target_rel}" escapes plugin root.') def walk_files() -> list[str]: results: list[str] = [] skip_dirs = {".git", "node_modules", "__pycache__", ".venv", "venv"} for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False): dirnames[:] = [d for d in dirnames if d not in skip_dirs] base = Path(dirpath) for name in [*dirnames, *filenames]: full = base / name rel = full.relative_to(ROOT).as_posix() real = full.resolve() if real != ROOT and ROOT not in real.parents: err(f'Symlink "{rel}" resolves outside plugin root ({real}).') for filename in filenames: results.append((base / filename).relative_to(ROOT).as_posix()) return results # --------------------------------------------------------------------------- # 1. Validate Root plugin.json (Agent Plugins Spec v1.0.0) # --------------------------------------------------------------------------- ALLOWED_PLUGIN_KEYS = { "$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions", } KEBAB_SLUG = re.compile(r"^[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?$") REVERSE_DOMAIN = re.compile(r"^[a-z0-9-]+(\.[a-z0-9-]+)+$") SEMVER = re.compile(r"^\d+\.\d+\.\d+") plugin_manifest: dict | None = None if not is_file("plugin.json"): err("Missing required root file: plugin.json") else: plugin_manifest = read_json("plugin.json") if isinstance(plugin_manifest, dict): for key in plugin_manifest: if key not in ALLOWED_PLUGIN_KEYS: err( f'plugin.json: Disallowed top-level property "{key}". ' 'Vendor keys must go inside "extensions".' ) name = plugin_manifest.get("name") if not isinstance(name, str) or not KEBAB_SLUG.match(name): err( f'plugin.json: "name" is required and must be lowercase kebab-case (got "{name}").' ) version = plugin_manifest.get("version") if not isinstance(version, str) or not SEMVER.match(version): err( f'plugin.json: "version" is required and must follow semver (got "{version}").' ) description = plugin_manifest.get("description") if not isinstance(description, str) or not description.strip(): err('plugin.json: "description" is required and must be a non-empty string.') extensions = plugin_manifest.get("extensions") if extensions is not None: if not isinstance(extensions, dict): err( 'plugin.json: "extensions" must be an object keyed by reverse-domain identifiers.' ) else: for ns in extensions: if not REVERSE_DOMAIN.match(ns): err( f'plugin.json: Extension key "{ns}" is not a valid reverse-domain identifier (e.g. "com.openai").' ) # --------------------------------------------------------------------------- # 2. Validate Root mcp.json (Agent Plugins Spec v1.0.0) # --------------------------------------------------------------------------- if exists("mcp.json"): if not is_file("mcp.json"): err("mcp.json must be a file.") else: mcp = read_json("mcp.json") if isinstance(mcp, dict): for key in mcp: if key not in {"$schema", "mcpServers"}: err(f'mcp.json: Disallowed top-level property "{key}".') servers = mcp.get("mcpServers") if not isinstance(servers, dict): err('mcp.json: Missing or invalid "mcpServers" object.') else: for server_name, cfg in servers.items(): if not isinstance(cfg, dict): err(f"mcp.json -> {server_name}: Server config must be an object.") continue transport = cfg.get("type") if transport not in {"stdio", "streamable-http", "sse"}: err( f'mcp.json -> {server_name}: Invalid or missing "type" ' "(must be stdio, streamable-http, or sse)." ) if transport == "stdio": cmd = cfg.get("command") if not isinstance(cmd, str) or not cmd or re.search(r"\s", cmd): err( f'mcp.json -> {server_name}: "command" must be a single executable token with no spaces.' ) if "args" in cfg and not isinstance(cfg["args"], list): err(f'mcp.json -> {server_name}: "args" must be an array.') if transport in {"streamable-http", "sse"} and not cfg.get("url"): err(f'mcp.json -> {server_name}: Remote transport requires a "url".') # --------------------------------------------------------------------------- # 3. Validate Portable skills/ Directory # --------------------------------------------------------------------------- if exists("skills"): if not is_dir("skills"): err("skills must be a directory.") else: for entry in sorted((ROOT / "skills").iterdir()): if not entry.is_dir(): warn( f"skills/{entry.name}: Loose file in skills/ root will be ignored; skills must be subdirectories." ) continue skill_dir = f"skills/{entry.name}" skill_md = f"{skill_dir}/SKILL.md" if not KEBAB_SLUG.match(entry.name): err(f"{skill_dir}: Skill folder name must be lowercase kebab-case.") if not is_file(skill_md): err(f"{skill_dir}: Missing required SKILL.md file.") continue fm = parse_frontmatter((ROOT / skill_md).read_text(encoding="utf-8"), skill_md) if fm is not None: fm_name = fm.get("name") if not fm_name: err(f'{skill_md}: Missing required frontmatter "name".') elif fm_name != entry.name: err( f'{skill_md}: Frontmatter name "{fm_name}" does not match folder name "{entry.name}".' ) if not fm.get("description"): err(f'{skill_md}: Missing required frontmatter "description".') # --------------------------------------------------------------------------- # 4. Validate Root Directory Entries & Reverse-Domain Alignment # --------------------------------------------------------------------------- KNOWN_ROOT_DIRS = { "skills", "scripts", "assets", ".claude-plugin", "agents", "hooks", "commands", ".opencode", } KNOWN_ROOT_FILES = { "plugin.json", "mcp.json", ".mcp.json", ".lsp.json", "README.md", "LICENSE", "AGENTS.md", "plugin-tree.schema.yaml", } ALLOWED_HIDDEN = {".claude-plugin", ".opencode", ".mcp.json", ".lsp.json"} declared_extensions = set( (plugin_manifest.get("extensions") or {}).keys() if isinstance(plugin_manifest, dict) and isinstance(plugin_manifest.get("extensions"), dict) else [] ) for entry in sorted(ROOT.iterdir()): if entry.name.startswith(".") and entry.name not in ALLOWED_HIDDEN: continue if entry.is_dir(): if REVERSE_DOMAIN.match(entry.name): if entry.name not in declared_extensions: err( f'Root directory "{entry.name}/" has no matching key under ' f'"extensions.{entry.name}" in plugin.json.' ) elif entry.name not in KNOWN_ROOT_DIRS: warn(f'Unrecognized root directory "{entry.name}/" (ignored by v1.0.0 clients).') elif entry.is_file() and entry.name not in KNOWN_ROOT_FILES: warn(f'Unrecognized root file "{entry.name}" (ignored by v1.0.0 clients).') # Check OpenAI referenced hook path if declared if isinstance(plugin_manifest, dict):

### Usage ```bash python3 scripts/validate_plugin.py .

name: Validate Agent Plugin on: [push, pull_request] jobs: validate: runs-on: ubuntu-latest steps: - uses: actions/checkout@v4 - uses: actions/setup-python@v5 with: python-version: "3.12" - run: python3 scripts/validate_plugin.py .

validate_plugin.py

Cross-file MCP tool checks to ensure every MCP server referenced in your Copilot/Claude/Codex subagents is defined in mcp.json

Live JSON Schema validation against the official agent-plugins.org/schemas/1.0.0/ schemas
