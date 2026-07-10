# Module 1: Extraction

**Goal:** turn raw session history into small, structured digest files, without ever
loading the raw history into an AI's reasoning context.

**In the live workshop, this step runs automatically** as Step 2 of the single
prompt in `00-generate-my-report-prompt.md`. This module is background reading:
what happened under the hood, and what to know if you want to adapt or rerun
this part yourself later.

## Why extraction is its own step

Two reasons this isn't "just ask the AI to read your history":

1. **Context budget.** A few months of real usage is tens of megabytes of JSONL,
   far more than fits in any context window, and even if it fit, most of it is
   noise (tool-call plumbing, not the signal you want).
2. **Privacy.** Raw transcripts may contain project names, credentials-adjacent
   text, or things you don't want an AI (or a screen-share audience) reading
   verbatim. A digest you designed captures the pattern without the raw payload.

So: a plain script does the mechanical pass, writes small digest files, and only
those digest files ever get read by an AI.

## What's in a Claude Code session transcript

Each session is one `.jsonl` file under `~/.claude/projects/<project-name>/`, one
JSON object per line. The lines that matter:

- `type: "user"` with `promptSource: "typed"`: things you actually typed (not tool
  results, not system messages)
- `type: "assistant"` with `content[].type: "tool_use"`: every tool call, which
  tool, and (for `Task`/`Agent` calls) which subagent type
- `permissionMode: "plan"` events: when plan mode was entered
- `isCompactSummary` and compaction markers: when context ran out
- tool results with `is_error: true`: failures

## What the script produces

```bash
python3 templates/extract_template.py ~/.claude/projects /path/to/output-dir
```

Per project:
- `<project>-user-messages.md`: every genuine typed message, timestamped
- `<project>-stats.json`: per-session counts: messages, tool-call histogram,
  subagent types used, plan-mode entries, tool errors, compactions
- `global-stats.json`: the same, rolled up across all projects

If you ever run this by hand, open one `-stats.json` file and one
`-user-messages.md` file together. It's already interesting before any AI
touches it, most people spot a pattern in the raw counts alone (for example,
"half my sessions have zero plan-mode entries").

## If you're not using Claude Code

See `07-appendix-other-tools.md` for adapting this step to ChatGPT exports,
Cursor, or plain pasted chat logs. The goal (structured digest, no raw payload
into a reasoning context) is the part that transfers, the parsing details
differ per tool.
