<!--
Kitchen-sink template: Copilot prompt (slash command) — com.github.copilot/commands/<name>.md
Docs: prompt files are a VS Code Copilot feature; in agent plugins this directory maps to the same surface.
Schema: NONE PUBLISHED for the plugin packaging; treated as a prompt file (.prompt.md analogue).
-->
---
description: REQUIRED — string; shown in the / menu; one line
mode: OPTIONAL — 'agent' | 'edit' | 'ask' (prompt-file semantics on VS Code; may be ignored elsewhere)
tools: OPTIONAL — list of tool names available to this prompt; unset = session default
model: OPTIONAL — string; pin a model for this prompt
argument-hint: OPTIONAL — string; input affordance hint (VS Code only)
---

Prompt body. Use ${input:...} variables or plain {{placeholders}} per the host's substitution rules.
Keep it a self-contained task brief; do not rely on prior chat context beyond what the host injects.
