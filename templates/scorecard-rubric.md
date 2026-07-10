# Scorecard Rubric

Generalized from the 9 dimensions used in a real worked example. Pick the 5-9
dimensions your findings actually support with evidence, don't force a score onto
a dimension with nothing behind it.

For each dimension: a definition, what a low vs. high score looks like, and the
"because" you need to be able to state to justify any score.

## 1. Kickoff / context-setting quality
**Definition:** does a session's opening message state the goal, constraints, and
process, or does the AI have to infer them?
- Low: one-line asks with no context; the AI guesses scope, then guesses wrong.
- High: goal + why + constraints + process stated up front, consistently.

## 2. Planning discipline
**Definition:** is planning-before-executing used consistently on non-trivial work?
- Low: only happens when explicitly requested that session; otherwise skipped.
- High: default behavior regardless of whether it was asked for that time.

## 3. Verification habits
**Definition:** is "done" checked (commands run, output read, feature exercised) or
taken on faith?
- Low: trusts "it's fixed" claims; bugs surface much later, often in a batch.
- High: verifies before moving on, consistently, even under time pressure.

## 4. Tooling leverage
**Definition:** are installed skills/commands/subagents actually used, or is
comparable work hand-built from scratch each time?
- Low: zero or near-zero use of available shortcuts despite repeated matching asks.
- High: recognizable overlap between installed tools and what gets used.

## 5. Session hygiene
**Definition:** do sessions end at natural stopping points, or run until context
is exhausted (forcing compaction)?
- Low: frequent compactions, sessions spanning many real-world days.
- High: sessions map to one unit of work; handoffs are written at the end.

## 6. Scope control
**Definition:** one concern per message/session, or several bundled together?
- Low: multi-ask messages; sessions drift into unrelated work mid-stream.
- High: one ask per message; new ideas get parked, not chased immediately.

## 7. Correction durability
**Definition:** when a behavior is corrected, does it stay fixed, or recur?
- Low: the same correction repeats across multiple sessions before it sticks.
- High: a correction becomes a durable rule (written down) after being said once.

## 8. Retry / failure response
**Definition:** after something fails, does the next attempt change approach, or
repeat the same thing?
- Low: near-identical retries after a failure, more than once.
- High: a second failure triggers a diagnosis step or a different approach.

## 9. Model/effort routing (if applicable to your tool)
**Definition:** is expensive reasoning reserved for judgment calls, with mechanical
work delegated to cheaper/faster paths?
- Low: no differentiation, everything runs at the same cost/effort level.
- High: a clear, consistent split between judgment work and mechanical work.

---

## Scoring format

For each dimension you score, write:

```
<Dimension>: <score>/10, because <specific evidence: count, quote, or pattern>
```

Not: `Planning discipline: 6/10.`
Instead: `Planning discipline: 6/10, because 3 of 5 substantial sessions had zero
planning steps, while the 2 that did plan went noticeably smoother (fewer follow-up
corrections).`

If you can't finish the "because" clause with something from your Module 2
findings, you don't have enough evidence to score that dimension yet, leave it
out rather than guess.

## Trend tagging (optional, if your history spans enough time)

Next to each score, note: **improving** / **flat** / **slipping**, compare early
vs. late evidence. A flat, unaddressed dimension is usually your highest-priority
fix, since nothing is correcting it on its own.
