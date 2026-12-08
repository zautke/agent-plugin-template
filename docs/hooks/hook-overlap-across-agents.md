# Common Overlap Hooks Across Coding Agents

A cross-tool comparison of the hook/lifecycle-event systems scaffolded in this
directory (`claude-code.hooks.jsonc`, `github-copilot-cli.hooks.jsonc`,
`codex.hooks.jsonc`, `vscode.hooks.jsonc`, `cursor.hooks.jsonc`,
`opencode.hooks.jsonc`), identifying
which lifecycle moments are **universally or near-universally hookable**
versus which are **unique to one or two tools**.

Sourced from the 8 scaffold files in this directory and cross-checked against
the KB's [`CLI Coding Agent Hooks — Comparative Manual`](../../docs) (see that
document for full per-tool detail, exact I/O schemas, and citations — this
file is the condensed, overlap-focused view).

## How to read the matrix

Each row is a **canonical lifecycle moment** — a concept most or all tools
implement in some form, even if the exact event name, casing, and blocking
semantics differ. The cell shows the tool's native event name, or `—` if that
tool has no dedicated equivalent (with a note on the closest fallback where
one exists). The **Overlap** column is a plain count of tools with *some*
usable equivalent (dedicated event or documented fallback), out of 8.

| Canonical moment | Claude Code | Copilot CLI | Codex | VS Code | Cursor | Agy | OpenCode | Hermes | Overlap |
|---|---|---|---|---|---|---|---|---|---|
| Session start | `SessionStart` | `sessionStart` | `SessionStart` | `SessionStart` | `sessionStart` | — ¹ | `session.created` (observe-only) | `on_session_start` | 7/8 |
| Session end | `SessionEnd` | `sessionEnd` | — ² | — ² | `sessionEnd` | — ¹ | `session.deleted` (observe-only) | `on_session_end` | 5/8 |
| User prompt submit | `UserPromptSubmit` | `userPromptSubmitted` | `UserPromptSubmit` | `UserPromptSubmit` | `beforeSubmitPrompt` | — ³ | `chat.message` | `pre_llm_call` ⁴ | 7/8 |
| **Pre tool use** | `PreToolUse` | `preToolUse` | `PreToolUse` | `PreToolUse` | `preToolUse` | `PreToolUse` | `tool.execute.before` | `pre_tool_call` | **8/8** |
| **Post tool use** | `PostToolUse` | `postToolUse` | `PostToolUse` | `PostToolUse` | `postToolUse` | `PostToolUse` | `tool.execute.after` | `post_tool_call` | **8/8** |
| Post tool use *failure* (dedicated event) | `PostToolUseFailure` | `postToolUseFailure` | — ⁵ | — ⁵ | `postToolUseFailure` | — ⁵ | — ⁵ | — ⁵ | 3/8 |
| Permission/approval request (dedicated event) | `PermissionRequest` | `permissionRequest` | `PermissionRequest` | — ⁶ | — ⁶ | — ⁶ | `permission.ask` | `pre_approval_request` | 5/8 |
| Subagent start | `SubagentStart` | `subagentStart` | `SubagentStart` | `SubagentStart` | `subagentStart` | — ⁷ | — ⁷ | `subagent_start` | 6/8 |
| Subagent stop | `SubagentStop` | `subagentStop` | `SubagentStop` | `SubagentStop` | `subagentStop` | — ⁷ | — ⁷ | `subagent_stop` | 6/8 |
| Turn/agent stop (can force continuation) | `Stop` | `agentStop` | `Stop` | `Stop` | `stop` | `Stop` | — ⁸ | `pre_verify` ⁸ | 7/8 |
| Pre-compaction | `PreCompact` | `preCompact` | `PreCompact` | `PreCompact` | `preCompact` | — ⁹ | `experimental.session.compacting` | — ⁹ | 6/8 |
| Post-compaction | `PostCompact` | — ¹⁰ | `PostCompact` | — ¹⁰ | — ¹⁰ | — ⁹ | `experimental.compaction.autocontinue` | — ⁹ | 3/8 |
| Notification (fire-and-forget) | `Notification` | `notification` | — ¹¹ | — ¹¹ | — ¹¹ | — ¹¹ | `event` (generic) | — ¹¹ | 3/8 |
| MCP-specific pre/post (own event, not shared with generic tool hook) | — ¹² | `preMcpToolCall` | — ¹² | — ¹² | `beforeMCPExecution`/`afterMCPExecution` | — ¹² | — ¹² | — ¹² | 2/8 |
| Rewrite the model's/tool's own output | `updatedToolOutput` (on PostToolUse) | `modifiedResult` (on postToolUse) | — ¹³ | — | `updated_mcp_tool_output` (MCP only) | — | `output` mutation (on tool.execute.after) | `transform_llm_output`/`transform_tool_result`/`transform_terminal_output` | 5/8 |

**Footnotes:**
1. Agy has no dedicated session-start event; `PreInvocation` (fires before every model call, not just session start) is the closest community-documented proxy.
2. Codex's 10-event set and VS Code's 8-event set both omit a session-end hook entirely — `Stop` covers turn-end, not session-end, in either tool.
3. Agy has no dedicated prompt-submit event; `PreInvocation` is the closest analog but fires on every model call, not specifically the user's typed message.
4. Hermes's own docs explicitly name `pre_llm_call` as their `UserPromptSubmit` equivalent — it's the only hook whose return value can inject text into the user message.
5. Codex, VS Code, Agy, OpenCode, and Hermes fold failure information into the *generic* post-tool-use payload (an `error` field or thrown exception) rather than firing a separate event.
6. VS Code, Cursor, and Agy fold the permission decision into `PreToolUse`'s own output (`permissionDecision`/`permission`/`decision` field) instead of a separate event.
7. Agy and OpenCode expose no subagent lifecycle events — subagents are visible only as ordinary tool calls (`invoke_subagent` in Agy's matchable tool-name list; the `task` tool in OpenCode), covered by the generic pre/post-tool-use hooks.
8. OpenCode has no generic per-turn "stop" hook (its granularity is session-level, e.g. `session.idle`). Hermes's `post_llm_call` is observer-only; `pre_verify` is the one Hermes hook that can force another loop iteration, but only when code was actually edited that turn — a narrower trigger condition than the other tools' unconditional `Stop`.
9. Agy and Hermes have no compaction-lifecycle hook at all.
10. Copilot CLI, VS Code, and Cursor all have `preCompact` but no matching `postCompact` — compaction is observable going in, but not coming out, in these three.
11. Only Claude Code and Copilot CLI have a dedicated, named `Notification` event. OpenCode's generic `event` pub/sub hook is a de facto substitute (it can react to `session.idle`, `tui.toast.show`, etc.), but it's an observation mechanism, not a purpose-built notification hook.
12. Everyone else (Claude Code, Codex, VS Code, Agy, OpenCode, Hermes) routes MCP tool calls through the same generic `PreToolUse`/`tool.execute.before`-style hook, distinguished only by a naming convention in the tool name (e.g. `mcp__server__tool`) — not a separate event.
13. Codex's `hookSpecificOutput.updatedInput` field exists in schema but its consumer code path was never traced/confirmed by the KB's research pass — treat Codex's output-rewrite capability as unverified, not absent.

## The two truly universal hooks

Only **`PreToolUse`** and **`PostToolUse`** (under whatever local name) appear
in all 8 tools with a working, documented mechanism. If you're building
anything that needs to run on every coding agent — an audit logger, a
destructive-command blocker, a secret-redaction filter — these are the only
two lifecycle moments you can rely on unconditionally. Every other row in the
matrix has at least one tool that either omits it, folds it into a broader
event, or exposes it at a different granularity (session vs. turn vs. tool
call).

## Wire-protocol convergence (transport, not events)

Independent of which *events* exist, most tools converged on the same
mechanical shape for hook subprocesses:

- **JSON on stdin, JSON on stdout, subprocess-based** — Claude Code, Codex,
  GitHub Copilot CLI, VS Code, Cursor, Agy, and Hermes's shell-hook tier (7/8
  "surfaces" — Hermes's *plugin* tier is in-process Python, but its *shell*
  tier follows this convention).
- **The outlier: OpenCode.** Plugins run in-process as JS/TS inside the same
  Bun runtime as the agent — there is no subprocess/stdin/stdout boundary at
  all. A hook mutates a shared JS object directly; "blocking" is a thrown
  `Error`, not an exit code.
- **Exit-code-2-means-block is the dominant convention** — Claude Code,
  Codex, Cursor, and (mostly) Copilot CLI and VS Code all treat exit code `2`
  as an explicit veto, with `stderr` carrying the reason.
- **Agy inverts this pattern** — scripts must **always** exit `0`, even when
  denying a call; denial is communicated purely through a required
  `decision` field in the JSON body. Any non-zero exit is treated as a
  crashed hook, not a denial, and aborts the turn. This is the single
  biggest gotcha if you're porting a hook script written against any other
  tool's convention to Agy.
- **`additionalContext`-style context injection** is a shared concept across
  Claude Code, Copilot CLI, Codex, VS Code, and Cursor (field name varies:
  `additionalContext` vs. `additional_context`), letting a hook append text
  to the model's context without touching the transcript directly.

## Compatibility shims — Claude Code's format as a de facto lingua franca

Three of the eight tools explicitly document the ability to **read Claude
Code's `.claude/settings.json` hook format directly**:

- **GitHub Copilot CLI** — ships a deliberate compatibility layer: it accepts
  both its native camelCase event names (`preToolUse`) and Claude's
  PascalCase names (`PreToolUse`) with Claude's exact matcher semantics, plus
  a runtime tool-name translation table (`bash`→`Bash`, `view`→`Read`,
  `create`→`Write`, etc.).
- **VS Code** — auto-imports `.claude/settings.json` and
  `.claude/settings.local.json` as a workspace/user hook source. **Caveat:**
  matcher patterns in imported files are parsed but **silently ignored** —
  every imported hook fires on every occurrence of its event, regardless of
  the matcher that was written for Claude Code. This is a real footgun when
  porting a narrowly-matched Claude Code hook into VS Code.
- **Cursor** — also auto-imports `.claude/settings(.local).json`, maps
  Claude's 8 classic event names 1:1 to its own (`PreToolUse`→`preToolUse`,
  `Stop`→`stop`, `UserPromptSubmit`→`beforeSubmitPrompt`, etc.), and accepts
  Claude's nested `hookSpecificOutput` output shape interchangeably with its
  own flat output fields.

Practical implication: a `PreToolUse`/`PostToolUse`/`Stop`/`SubagentStop`
hook script written once for Claude Code's stdin/stdout JSON contract is the
single most portable artifact you can build — it will run largely unmodified
on Copilot CLI, Cursor, and (with the matcher caveat above) VS Code, and
needs only field-name/casing adjustments for Codex and Agy.

## What's unique to just one or two tools (little to no overlap)

These exist in only one or two of the eight tools and have no real
equivalent elsewhere:

- **File-boundary hooks** (`beforeReadFile`, `beforeTabFileRead`,
  `afterTabFileEdit`, dedicated `afterFileEdit`) — essentially unique to
  **Cursor**. Every other tool treats a file edit as "just another tool
  call," visible only via the generic post-tool-use hook on an Edit/Write
  tool.
- **Shell-environment injection** (`shell.env`, fired before *every*
  subprocess spawn including the interactive terminal) — unique to
  **OpenCode**. Claude Code has a conceptually similar but mechanically
  different feature (writing `export` lines to `$CLAUDE_ENV_FILE` from
  `SessionStart`/`CwdChanged`/`FileChanged`).
- **Granular output-transform hooks** (`transform_tool_result`,
  `transform_terminal_output`, `transform_llm_output` as three separate,
  independently-triggerable hooks) — unique to **Hermes**; other tools that
  support output rewriting (Claude Code, Copilot CLI, Cursor) do it as a
  side-channel field on `PostToolUse`, not as dedicated events.
- **Task/Todo lifecycle** (`TaskCreated`/`TaskCompleted`) — unique to
  **Claude Code**'s agent-teams feature; OpenCode's `todo.updated` event-bus
  entry is observational only, not a comparable lifecycle pair.
- **Reactive filesystem/config watchers** (`FileChanged`, `CwdChanged`,
  `ConfigChange`, `WorktreeCreate`/`WorktreeRemove`) — unique to **Claude
  Code**; no other tool in this set exposes filesystem-watch or
  worktree-lifecycle hooks.
- **App-level, session-independent hook** (`workspaceOpen`, fires on
  workspace open/folder-change regardless of any agent session) — unique to
  **Cursor**.
- **Elicitation hooks** (`Elicitation`/`ElicitationResult`, intercepting an
  MCP server's mid-task request for user input) — unique to **Claude Code**.
- **Gateway-surface hooks** (`gateway:startup`, `session:reset`,
  `agent:step`, `command:*`) — unique to **Hermes**, and only relevant when
  running its Telegram/Discord/Slack/WhatsApp gateway rather than the CLI.
- **In-process request-shaping hooks** (`chat.params`, `chat.headers`,
  `tool.definition`, `experimental.provider.small_model`) — unique to
  **OpenCode**, made possible only because its plugins run in the same
  process as the agent rather than as external subprocesses.

## Bottom line

- If you want **one hook script that works nearly everywhere**: write it
  against `PreToolUse`/`PostToolUse` in Claude Code's stdin/stdout JSON
  shape. It's the only pair of moments with true 8/8 coverage, and the
  format itself is importable (with caveats) by three other tools.
- If you need **session-start/session-end symmetry**, drop Codex and VS Code
  from your assumptions — both lack a dedicated session-end hook.
- If you need **subagent visibility**, drop Agy and OpenCode — both surface
  subagents only as ordinary tool calls, not as their own lifecycle events.
- If you're writing for **Agy specifically**, remember its output/exit-code
  convention is inverted relative to every other tool in this set — always
  exit `0`, deny via the `decision` field.
- If you're writing for **OpenCode specifically**, there is no subprocess
  boundary at all — "porting" a hook script from any other tool means
  rewriting it as an in-process TS/JS function, not just changing field
  names.

## Sources

- `claude-code.hooks.jsonc`, `github-copilot-cli.hooks.jsonc`,
  `codex.hooks.jsonc`, `vscode.hooks.jsonc`, `cursor.hooks.jsonc`,
  `opencode.hooks.jsonc` — all in
  this directory; each file's header comment carries its own full source
  citations.
- KB: `CLI Coding Agent Hooks — Comparative Manual`
  (`master-kb/document/cli-coding-agent-hooks-comparative-manual`) —
  authoritative per-tool detail, exact schemas, and the 2026-07-03 Evolution
  Log entry documenting corrections applied to the Agy/Copilot CLI/Hermes
  scaffold files referenced above.

- [retired] 2026-10-28 — Hermes Agent was purged (`hermes.hooks.jsonc` removed); its column above is historical, like Agy (retired 2026-10-25).
