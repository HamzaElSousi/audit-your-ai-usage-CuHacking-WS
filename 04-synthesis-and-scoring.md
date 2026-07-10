# Module 3: Synthesis and Scoring

**Goal:** turn a pile of evidence-backed findings into a small number of scored,
prioritized verdicts you can actually act on.

**In the live workshop, this step runs automatically** as Step 4 of the single
prompt in `00-generate-my-report-prompt.md`. This module explains the rubric it
used, so you can read your own report critically instead of taking the scores
at face value.

## Why this step needs judgment, not just more automation

Extraction is mechanical. Fan-out analysis is parallelizable. Synthesis is where
judgment lives: which findings actually matter, which contradict each other,
which are the same pattern described twice, and what order to fix them in. The
prompt is instructed not to skip straight from "agents returned findings" to
"here's the report," it has to decide what's load-bearing first.

## The scorecard rubric

Full version: `templates/scorecard-rubric.md`. It defines dimensions like:

- **Kickoff and context-setting quality.** Do you front-load goal, constraints,
  and process, or does the AI have to guess?
- **Planning discipline.** Is planning-before-executing consistent, or does it
  only happen when you remember to ask for it?
- **Verification habits.** Do you confirm results yourself, or trust "done" claims?
- **Tooling leverage.** Are installed skills and shortcuts actually used, or is
  everything hand-built from scratch every time?
- **Session hygiene.** Do sessions end at a natural stopping point with a
  handoff, or run until context collapses?
- **Scope control.** One thing per session or message, or everything bundled together?
- **Correction durability.** When you correct a repeated behavior, does the fix
  stick, or does it get corrected again next time?

Not all of these get used, only the 5 to 7 that the findings actually support
with evidence. A manufactured score for a dimension with no evidence defeats
the point, and the prompt is told to skip those rather than guess.

## The scoring rule

Every score needs a "because": not "planning discipline: 6/10" but "planning
discipline: 6/10, because 3 of 5 substantial sessions had zero planning steps,
while the 2 that did went noticeably smoother." If a score in your report can't
finish that sentence, treat it with suspicion, that's a sign there wasn't enough
evidence behind it.

## Spotting trends

If your history spans enough time, findings get split by early versus late and
compared:
- **Improving**: a habit that was bad early and good late, real change, worth
  naming so you don't second-guess it later.
- **Flat**: unchanged across the whole period, usually the highest-priority fix
  since nothing is correcting it on its own.
- **Slipping**: was good, got worse, often correlates with time pressure, worth
  flagging especially because it means a strength is eroding, not just a known gap.

## What comes out of this module

A short list, 3 to 7 dimensions, each scored, each with a "because," ranked by
how much they're costing you. This is the spine of the report from Module 4 and
the input to deciding what to systemize in Module 5. Shorter and prioritized
beats exhaustive.
