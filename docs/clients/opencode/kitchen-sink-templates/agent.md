<!--
Kitchen-sink template: OpenCode subagent — ai.opencode/agents/<name>.md (markdown agent).
Docs: https://opencode.ai/docs/agents/  (fetched 2026-11-30; V2 config — legacy V1 keys listed at bottom)
Schema: https://opencode.ai/config.json (JSON config; agents also configurable there under "agent"/"agents")
Convention: everything optional; name comes from the FILENAME (agents/team/reviewer.md -> team/reviewer), not a frontmatter field.
Markdown BODY = the system prompt.
-->
---
description: OPTIONAL but recommended — string; one line; shown when opencode picks a subagent ("Use when ...")
mode: OPTIONAL — 'primary' | 'subagent' | 'all'  # default: primary for new agents; 'all' = usable both ways
model: OPTIONAL — string 'provider/model' with optional '#variant' suffix, e.g. anthropic/claude-sonnet-4-5#high; unset = inherits session model
steps: OPTIONAL — integer >= 1; max agentic iterations; final step drops tools and asks for a text summary
hidden: OPTIONAL — boolean; true = not listed in the agent switcher / subagent catalog (visibility only, NOT a permission boundary)
disabled: OPTIONAL — boolean; true = agent not loaded
color: OPTIONAL — '#rrggbb' hex string; UI accent color
permissions: OPTIONAL — ORDERED list of {action, resource, effect}; effect: 'allow' | 'ask' | 'deny'; wildcards supported; last matching rule wins; e.g. [{action: 'edit', resource: '*', effect: 'deny'}]
request: OPTIONAL — per-agent request overlays:
  headers: { "x-agent": "reviewer" }
  body: { "temperature": 0.1 }
---

<!-- Body = system prompt. Be explicit about scope, tools you expect, and output format. -->

You are a focused code reviewer. Report findings in severity order...

<!-- LEGACY V1 keys (deprecated; still parsed): tools (map name->bool), temperature, top_p, maxSteps, prompt (use body instead),
     `permission` (singular, object map) — prefer `permissions` above; do not ship a mix of both eras. -->
