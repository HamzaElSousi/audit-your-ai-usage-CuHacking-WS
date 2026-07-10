# Project Instructions Template

Copy into new projects as `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex), or
`.cursorrules` (Cursor). Fill the blanks with what YOUR Module 3 scorecard actually
found, this file should read as fixes for your specific patterns, not generic advice.

**Target: under 150 lines.** This is a contract the AI reads every session, not
documentation, a long file gets skimmed, not followed. Put deep reference material
in `docs/` and link to it instead of pasting it here.

**Why this file, not just remembering the rules:** a rule stated once in a chat gets
forgotten under time pressure, that's usually *why* it showed up as a repeated
finding in your report. Writing it here is the first rung of the "systemize it"
ladder from Module 5, the next rung up is a hook that enforces it automatically.

---

```markdown
# <Project Name>

<One sentence: what this is and who it's for.>

## Commands
- Dev server: `<command>`        <!-- so the agent never guesses -->
- Tests: `<command>`             <!-- see Workflow for who runs them -->
- Deploy to staging: `<command or steps>`
- Lint/typecheck: `<command>`

## Stack & structure
- <Stack, one line: e.g. Django 5 + React 18 + Postgres, Dockerized>
- <2–5 bullets: where things live. Only what's surprising, the agent can read code.>

## Hard constraints (do NOT)
<!-- Fill from your Module 3 "costs", each line here should map to a specific
     finding, not a generic best practice. -->
- Do NOT touch <file/module>, <one-word reason>.
- Do NOT run tests automatically; give me the command OR delegate to a cheap/fast
  model if your tool supports tiered models.
- Do NOT commit until we reach a milestone.
- <add your own, one per repeated correction from your report>

## Workflow (non-negotiable)
<!-- Fill from your Module 3 scorecard, these are examples; replace with your
     own actual fixes, in priority order. -->
1. **Plan first** for anything non-trivial; confirm open decisions with me
   (multiple-choice questions where possible) before implementing.
2. **Skill/pattern check:** before building a feature, check whether an existing
   tool, command, or pattern in this repo covers it; say which you checked.
3. **Definition of done:** tests pass AND the feature was exercised end-to-end on
   realistic data AND flagged to me for a look. "Tests pass" alone is not done.
4. **Failures:** after two identical failures, stop retrying, diagnose root
   cause and present options instead of trying the same thing again.
5. **Scope:** new ideas mid-task go to BACKLOG.md, not into the current task.
6. **Session end:** update State.md (done / in-flight / next 3 steps / gotchas)
   before wrapping up, so the next session can resume without re-deriving context.

## Design work (if this project has UI)
- Never build from adjectives alone. Require: reference examples, a concrete
  direction (palette/type/layout), and a cheap mockup for approval before real code.
- Critique one screen at a time, with concrete nouns (spacing, contrast, motion),
  not vibes ("make it pop").

## Gotchas
- <Anything that bit you before: env quirks, auth steps, path issues, flaky deps.>
```

---

## How to fill this in from your own report

Don't copy the example bullets above verbatim, they're illustrations. For each
line, go back to your Module 3 scorecard and ask: *which finding does this line
fix?* If you can't name one, delete the line, an instructions file full of
generic advice is exactly as ignorable as no file at all.

| Section | Fill it from |
|---|---|
| Commands | Any session where the AI guessed wrong at how to run/test something |
| Hard constraints | Corrections you had to repeat more than once |
| Definition of done | Any "it was actually broken" discovery that came after a "done" claim |
| Failures rule | Any retry loop where the same thing was tried 2+ times unchanged |
| Scope rule | Any session that drifted into unrelated work, or any multi-ask message |
| Session end / State.md | Any session that ran long enough to need compaction, or any
| | confusion resuming a session without a handoff |
| Design section | Any design feedback loop that took several rebuilds to converge |
