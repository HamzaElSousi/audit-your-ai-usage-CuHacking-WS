# Fan-Out Analysis Agent Prompt Template

Copy this, fill in the bracketed parts, and hand it to a subagent (or a fresh AI
session, if your tool doesn't support spawning subagents directly). One of these
per slice, see `03-parallel-analysis.md` for how to pick slices.

Every fan-out agent gets the SAME contract below, only the input files and slice
description change between agents.

---

```
You are analyzing [MY NAME/ROLE]'s AI coding-assistant usage from extracted session
digests. Your slice: [DESCRIBE THE SLICE, e.g. "the 'checkout-service' project,
4 sessions, March-June 2026" or "the first half of my history, Jan-Mar 2026"].

Read these files fully:
- [PATH TO <slice>-user-messages.md]
- [PATH TO <slice>-stats.json]

The user-messages file contains every message I actually typed, timestamped. The
stats file has per-session tool-call histograms, plan-mode entries, subagent/skill
usage, tool errors, and compaction counts.

Produce an evidence-backed analysis in exactly this structure:

## Slice context
1-3 sentences: what was being built/worked on, over what period.

## Findings
For each finding: a one-line pattern statement, tagged STRENGTH or COST, 1-3 short
verbatim quotes (≤120 chars each) with dates, and how often it occurs (a count or
"in most messages"). Cover at minimum:
- Context-setting quality: does the opening of each session state goal, constraints,
  and process, or does the AI have to guess?
- Correction patterns: when a behavior gets corrected, does it recur later (meaning
  the fix didn't stick) or does it get resolved for good?
- Verification habits: is "done" verified (commands run, output checked, feature
  exercised) or trusted at face value?
- Planning discipline: is planning-before-executing consistent across sessions with
  comparable complexity, or does it depend on whether it was explicitly requested?
- Tooling leverage: are installed skills/shortcuts/subagents used, or is everything
  hand-built from scratch each time (check stats.json's skill/subagent fields)?
- Session hygiene: do sessions end at a natural point, or run long enough to need
  compaction (check the stats.json compaction/session-span fields)?
- Scope control: one concern per message/session, or several bundled together?

## Top findings
The 3-5 most load-bearing findings for this slice, one sentence each, marked
STRENGTH or COST, ordered by how much impact they have.

RULES (non-negotiable):
- Every claim needs a quote or a count from the files. If you can't support a
  claim with one, drop it, do not include unsupported generalizations.
- Quote verbatim, typos included, don't clean it up.
- Note timestamps so a later synthesis step can compare early vs. late behavior.
- Do not speculate about anything not visible in the provided files.
```

---

## Notes for the person running this

- If you're running 2-3 of these in parallel (recommended for larger histories),
  give each one a genuinely separate slice, never the same files twice.
- Keep the "RULES" block verbatim across all your fan-out agents. That consistency
  is what makes their outputs mergeable in Module 3 without re-reading everything.
- If an agent comes back with vague, unsupported claims anyway, that's a signal to
  tighten the slice (too much data, it skimmed) or restate the rules more forcefully, not to accept the output as-is.
