# Appendix: Adapting to Other AI Tools

Module 1's script (`templates/extract_template.py`) is built for Claude Code's local
`~/.claude/projects/*.jsonl` transcripts. The rest of the workshop (fan-out analysis,
scoring, report, systemize) is **tool-agnostic**, only the extraction step changes.

## ChatGPT (web or API history export)

1. Export your data: ChatGPT Settings → Data Controls → Export. You'll get a
   `conversations.json`.
2. Its structure differs from Claude Code's JSONL (a nested `mapping` tree per
   conversation rather than flat timestamped lines). Adapt the extraction script's
   parsing section to walk that tree and pull: your own messages (`author.role ==
   "user"`), timestamps, and conversation titles as a stand-in for "project."
   There's no tool-call histogram to build (ChatGPT's tool use isn't logged the
   same way), the digest becomes message-text-only, which still supports Modules
   2-4 fully (the fan-out prompts just skip the tooling-usage findings category).

## Cursor

Session history lives per-workspace in Cursor's local storage (varies by version
and OS, check Cursor's docs for the current path, it has changed between
versions). If you can export or copy conversation text, treat each conversation
like a Claude Code "session" for digest purposes: pull your own messages, skip the
rest. Cursor does log some tool/diff actions, include them in the stats digest if
accessible, following the same "counts and histograms, not raw content" principle.

## Codex CLI / other agentic CLIs

Most agentic CLIs keep some form of local session log (check the tool's docs for
the storage path/format, often JSONL similar to Claude Code, sometimes a plain
log file). The extraction principle is identical: parse whatever structured log
exists, pull typed user messages + a tool-call histogram if the format supports it,
write the same two-file-per-session digest shape (`*-user-messages.md` +
`*-stats.json`) so Modules 2-4 work unchanged.

## No exportable history at all (copy-pasted chat logs)

If your AI tool has no local file and no export, you can still do this with plain
copy-pasted transcript text:
1. Paste each conversation into its own `.md` file, one per session, named/dated
   consistently.
2. Skip the tool-call histogram (you likely don't have that data), the digest is
   just the message text, and the fan-out agents' "tooling" findings category
   becomes "not applicable" rather than being scored.
3. Everything from Module 2 onward works exactly the same on this thinner input, you just start with less signal, which mainly limits how deep the tooling and
   session-hygiene dimensions of the scorecard can go.

## The one part that doesn't change

Whatever the source, the same three rules from Module 1 still apply: extraction is
mechanical and separate from analysis, raw content never enters a reasoning context
directly (only your digest does), and the digest format should stay small enough
that a fan-out agent can read its whole slice in one pass.
