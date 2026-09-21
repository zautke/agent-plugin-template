<!--
Kitchen-sink template: Agent Skills SKILL.md — ALL frontmatter properties, fully enumerated.
Docs: https://agentskills.io/specification
Schema: NONE OFFICIAL. Derived schema vendored at docs/schemas/skill.schema.json (encodes the spec + skills-ref validator rules; additionalProperties: false).
Convention: REQUIRED = required by the spec; lowercase = optional. The complete property set is exactly these six — any other key is rejected by the derived schema. Client extensions (e.g. Claude Code additions) live in docs/clients/<client>/kitchen-sink-templates/, not here.
-->
---
# --- name (required) ---
name: REQUIRED — string, 1-64 chars; lowercase unicode alphanumerics + single hyphens; MUST NOT start/end with '-' or contain '--'; MUST equal the parent directory name (agentskills.io/specification#name-field)
# --- description (required) ---
description: REQUIRED — string, 1-1024 chars; what the skill does AND when to use it; include the keywords an agent matches on; shown at startup for every skill, so spend the budget on discovery signal, not prose
# --- license (optional) ---
license: OPTIONAL — string; short license name ("MIT", "Apache-2.0") or name of a bundled license file ("LICENSE.txt"); keep it short
# --- compatibility (optional; OMIT for most skills) ---
compatibility: OPTIONAL — string, 1-500 chars; environment requirements: intended product, system packages, network access; e.g. "Requires git and gh CLI; network access to github.com"
# --- allowed-tools (optional, EXPERIMENTAL) ---
allowed-tools: OPTIONAL — string; space-separated pre-approved tools, e.g. "Bash Read Edit" (not a YAML list); support varies by agent implementation
# --- metadata (optional) ---
metadata: OPTIONAL — map<string,string>, e.g. author: "you", version: "1.0.0"; keys are client-defined; choose reasonably unique key names to avoid collisions
# --- (no other properties are defined; agents must not rely on undefined keys) ---
---

<!--
Body: free-form Markdown. Recommended: step-by-step instructions, input/output examples, edge cases.
Keep the body < 500 lines and ~5k tokens; split detail into references/ (agent reads on demand) or scripts/ (offload work).
Load order: frontmatter (always) → body (on activation) → referenced files (on demand).
File layout: SKILL.md at skill root; optional scripts/, references/, assets/; reference files by relative path from the skill root; avoid deep nesting.
-->

# <skill title>

Step-by-step instructions here.

## Examples

## Edge cases
