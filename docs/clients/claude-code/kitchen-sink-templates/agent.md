<!--
Kitchen-sink template: Claude Code subagent — <plugin>/agents/<name>.md — FULL frontmatter, fully enumerated.
Docs: https://code.claude.com/docs/en/sub-agents
Schema: NONE PUBLISHED; unknown frontmatter keys are silently ignored (verify with `claude --debug` → 'does not recognize').
Convention: REQUIRED = required; lowercase = optional. Plugin subagents IGNORE hooks, mcpServers and permissionMode — put those in the plugin instead.
Ignored for plugin agents: hooks, mcpServers, permissionMode. Initial-prompt fields (initialPrompt) act only with `claude --agent`.
-->
---
name: REQUIRED — string ≤256 chars, unique per install scope; used for invocation (my-plugin:my-agent); no ':'; plugin prefix added automatically
description: REQUIRED — string; WHEN to delegate; combined non-built-in descriptions >15k tokens trigger a startup warning; include "Use proactively…" cues
tools: OPTIONAL — comma-separated string ("Read, Grep, Bash") or YAML list; inherits ALL tools if omitted; no resolvable tools → agent fails to launch
disallowedTools: OPTIONAL — same format; removes entries (a specifier like Bash(git push *) still removes the whole tool)
model: OPTIONAL — 'sonnet' | 'opus' | 'haiku' | 'fable' | full model ID ('claude-opus-5-5') | 'inherit'; default = subagent model order
permissionMode: OPTIONAL — 'default' | 'acceptEdits' | 'auto' | 'dontAsk' | 'bypassPermissions' | 'plan' | 'manual'; IGNORED for plugin agents
maxTurns: OPTIONAL — integer ≥1; hitting the cap marks output partial (resumable)
autoCompactWindow: OPTIONAL — integer ≥ 100000; per-agent auto-compact threshold (v2.1.296+)
skills: OPTIONAL — YAML list of skill names to preload (full bodies injected at startup)
mcpServers: OPTIONAL — list of server NAMES referencing configured servers, or inline maps {name: {…}}; IGNORED for plugin agents
hooks: OPTIONAL — lifecycle hooks scoped to this agent (same shape as hooks.json minus the wrapper); IGNORED for plugin agents
memory: OPTIONAL — 'user' | 'project' | 'local'; persistent memory scope across sessions
background: OPTIONAL — boolean; true = always run in background even if the parent would wait
omitClaudeMd: OPTIONAL — boolean; true = skip user/project/local CLAUDE.md (managed policy still loads)
effort: OPTIONAL — 'low' | 'medium' | 'high' | 'xhigh' | 'max'; overrides session effort, not CLAUDE_CODE_EFFORT_LEVEL
isolation: OPTIONAL — 'worktree' to run in a temporary git worktree forked from the default branch
color: OPTIONAL — red | blue | green | yellow | purple | orange | pink | cyan (UI only)
initialPrompt: OPTIONAL — first user turn when run as the main session agent (--agent); prepended to user prompt
experimental:
  cacheTtl: OPTIONAL — '5m' | '1h'; prompt-cache TTL for this agent (v2.1.248+)
---

<!-- Body = the subagent's SYSTEM PROMPT. Be explicit about scope, method, and output format. -->

You are a ...
