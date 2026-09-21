#!/bin/sh
# PostToolUse hook (Claude Code / Codex): remind to re-validate after edits.
# Advisory only -- never blocks.
echo '{"systemMessage": "agent-plugin-template: run scripts/validate.py to re-check conformance"}'
exit 0
