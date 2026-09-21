# Schematic patterns & enforcement

The recurring question behind this template: **"Where does X file go, and how do we keep clients from stepping on each other?"** These are the blessed patterns. Deviations fail `scripts/validate.py` or review.

## Pattern 1 — Portable core, thin client overlays

```
<repo>/
├── plugin.json  mcp.json  skills/     ← Agent Plugins 1.0 (all conformant clients)
├── com.github.copilot/                ← VS Code / Copilot only
├── ai.opencode/                       ← OpenCode (provisional)
├── .claude-plugin/ .codex-plugin/     ← legacy/compat manifests (ignored by spec clients)
├── agents/ hooks/  (+ .mcp.json opt.)  ← Claude Code native (ignored by spec clients)
└── docs/  (incl. schemas/, examples/, kitchen-sink-templates/, clients/)  scripts/   ← repo hygiene, ignored by all clients
```

Rule: **nothing portable ever lives inside a client overlay, and no client overlay ever edits the portable core.** Overlays add; they never shadow.

## Pattern 2 — AGENTS.md is for the repo, skills are for the product

`AGENTS.md` at the root instructs agents working ON this repo. It is invisible to plugin clients. User-facing behavior ships as `skills/<name>/SKILL.md` (+ `references/`, `scripts/`, `assets/`). If you catch instructions living only in `AGENTS.md` that end users need, move them into a skill — that is the single most common template mistake.

## Pattern 3 — Namespace discipline

Reverse-domain, owned by the client: `com.github.copilot` (GitHub), `com.openai` (OpenAI), `ai.opencode` (opencode.ai, provisional). Client-specific *manifest data* → `extensions.<ns>` in root `plugin.json`. Client-specific *files* → top-level `<ns>/` directory. Never nest one client's namespace inside another's, never invent unregistered top-level dot-dirs for clients that publish their own convention (check their docs first).

## Pattern 4 — Single-token commands, expansion only where legal

`mcp.json` commands are ONE token; arguments go in `args`. `${PLUGIN_ROOT}`/`${PLUGIN_DATA}` appear ONLY in `args`, `env` values, `cwd` — never in `command`, `env` keys, URLs, or headers. `cwd` ∈ {`./…`, `${PLUGIN_ROOT}[/…]`, `${PLUGIN_DATA}[/…]`}. Secrets never appear; auth is client-managed.

## Pattern 5 — Dual-format compat via mirroring + parity check

Claude Code needs `.claude-plugin/plugin.json` + `.mcp.json`; Codex accepts `.codex-plugin/plugin.json`. These duplicate root data. Enforcement:
- `validate.py` asserts `.mcp.json` server names == `mcp.json` server names, when `.mcp.json` exists.
- Human/agent rule: bump `version` in all three manifests together.
- If they ever need to diverge semantically, fork the compat files deliberately and document why in `CHANGELOG.md`.

## Pattern 6 — Empty-but-valid over fleshed-out-but-broken

`mcp.json` with `"mcpServers": {}` is valid. A template whose example server crashes on install is worse than a minimal one that works. The included `servers/example-echo.py` is dependency-free (stdlib only) and verified: it answers `initialize`, `tools/list`, `tools/call`.

## Pattern 7 — Fail loud in dev, fail safe in prod

`scripts/validate.py` exits non-zero on any violation and is the CI gate. `scripts/post-edit-check.sh` (wired as a PostToolUse hook) reminds agents to re-run it; it never blocks.

## Pattern 8 — Docs are normative here

`docs/` outranks inline comments. If code and docs disagree, fix the docs in the same commit, or file it in `CHANGELOG.md` under "Unreleased".

## Anti-patterns (rejected in review)

- Root `AGENTS.md` treated as plugin behavior.
- `command: "node server.js"` (multi-token) or shell pipelines in `command`.
- `env: {"PLUGIN_ROOT": "..."}` — reserved; entry is invalid.
- Absolute paths (`/Users/...`) anywhere in manifests.
- `skills/foo/SKILL.md` with `name: bar` (must equal `foo`).
- Client overlays editing root portable files.
- `version: "1.0"` without semver intent — allowed by spec, but inconsistent with this template's SemVer rule.
