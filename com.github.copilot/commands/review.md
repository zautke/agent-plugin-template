---
description: Review this plugin for Agent Plugins 1.0 conformance
---

Review this repository against the Agent Plugins 1.0 specification and this template's docs (see `docs/verification.md`).

1. Run `scripts/validate.py`.
2. Verify `skills/`, `mcp.json`, and `plugin.json` match the vendored schemas and spec rules.
3. List any client extension files outside their documented namespaces.
4. Output a pass/fail checklist with file paths.
