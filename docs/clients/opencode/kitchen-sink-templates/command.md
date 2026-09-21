<!--
Kitchen-sink template: OpenCode custom command — ai.opencode/commands/<name>.md  (legacy dir: .opencode/command/)
Docs: https://opencode.ai/docs/commands/
Schema: frontmatter is opencode's config.json-derived schema; body = template text.
-->
---
description: OPTIONAL — string; one line shown in the / menu
agent: OPTIONAL — string; agent to run this command with (defaults to current agent)
model: OPTIONAL — string; 'provider/model[#variant]'
subtask: OPTIONAL — boolean; run as a subagent (legacy alias: 'subagent')
---

<!-- Body: the prompt template. Reference args with the host's substitution syntax; keep it self-contained. -->
Review the staged diff: !`git diff --cached`
