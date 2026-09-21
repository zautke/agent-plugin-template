# Verification

## Quick start

```sh
python3 -m venv .venv && .venv/bin/pip install jsonschema   # once
.venv/bin/python scripts/validate.py
```

Expected tail: `RESULT: PASS`. Exit code 0 = pass, 1 = fail.

## What validate.py checks

1. **Schema validation** of `plugin.json` and `mcp.json` against the vendored official 1.0.0 schemas (`jsonschema`, draft 2020-12). Falls back to a reduced structural check if `jsonschema` is absent (warns loudly).
2. **Spec-level rules JSON Schema can't express** (§4.1, §10.1): plugin-relative path containment for stdio `command`, allowed `cwd` forms, `$schema` version match between the two manifests.
3. **Naming**: plugin `name` regex from §5.5.
4. **Skills**: every `skills/<dir>/SKILL.md` exists; frontmatter parses; `name` == directory and matches the Agent Skills regex; `description` present and ≤1024 chars.
5. **Compat parity**: `.mcp.json` server names == `mcp.json` server names (checked only when `.mcp.json` exists; the template does not ship one); all compat manifests parse.
6. **Target existence**: every `./`-relative stdio `command` exists on disk.

## Extending the checker

- Keep checks deterministic and offline. No network calls in `validate.py`.
- New checks go in a new `print("== … ==")` section; accumulate failures in `failures`, never `sys.exit` early.
- If upstream schemas change, refresh per `schemas.md`, then re-run and reconcile failures.

## Manual verification matrix (per release)

| Check | How |
|-------|-----|
| Claude Code loads plugin | `claude --plugin-dir .` → `/plugin` lists `agent-plugin-template`; ship a skill under `skills/` first (see `docs/examples/example-skill/`), then confirm `/agent-plugin-template:<skill>` is invocable |
| Codex loads plugin | `codex plugin marketplace add .` (or `@plugin-creator`), confirm skills listed |
| Copilot/VS Code | Install via MCP/Plugins view; ship a skill under `skills/` and confirm it activates; check `com.github.copilot/` files load |
| OpenCode (community loader) | `opencode-agent-plugins` pointed at repo root; `/ap status` lists plugin |
| Hook smoke test | Trigger a Write/Edit; confirm `post-edit-check.sh` output appears |
| MCP server | `echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' \| ./servers/example-echo.py` returns the `echo` tool |

## CI

Add as a pre-commit / CI step:

```yaml
- run: python3 -m venv .venv && .venv/bin/pip install -q jsonschema && .venv/bin/python scripts/validate.py
```
