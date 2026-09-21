<!--
Kitchen-sink template: GitHub Copilot custom agent — com.github.copilot/agents/<name>.agent.md
Docs: https://docs.github.com/en/copilot/reference/custom-agents-configuration  (GitHub.com agents)
      https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference (VS Code agent plugins)
Schema: NONE PUBLISHED. `tools` accepts a YAML list or comma-separated string; unknown keys are ignored.
-->
---
name: OPTIONAL — string; display name (defaults to filename); no strict pattern enforced
description: REQUIRED — string; what the agent does; shown in agent pickers; be specific, this drives delegation
target: OPTIONAL — 'vscode' | 'github-copilot'; unset = both environments
tools: OPTIONAL — list of tool names/aliases or comma-separated string; unset = ALL tools; e.g. ['search', 'read', 'execute'] ('search','read','edit','execute','web','agent'...) — exact tool aliases vary by host
model: OPTIONAL — string; model id, e.g. 'gpt-5', or 'inherit' to follow the session model
disable-model-invocation: OPTIONAL — boolean (default false); true = agent never auto-invoked, manual only
user-invocable: OPTIONAL — boolean (default true); false hides it from pickers (YAML-only in some surfaces)
infer: OPTIONAL — RETIRED — use disable-model-invocation + user-invocable instead (kept in docs for compatibility)
handoffs: OPTIONAL — list of handoff targets offered after the agent finishes (VS Code UI; ignored on GitHub.com)
argument-hint: OPTIONAL — string; hint text for the input box (VS Code/IDE only; ignored on GitHub.com cloud agents)
---

<!-- Body = the agent's instructions (system prompt). Keep it task-scoped; agents run with fresh context. -->

You are a ...
