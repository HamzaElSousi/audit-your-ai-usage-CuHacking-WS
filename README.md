# Audit Your Own AI Usage: A Workshop

Teach people to mine their own AI coding-assistant history for what they're doing
right, what's costing them, and what's worth turning into automatic infrastructure.
A presentation for most of the time, then one hands-on finale: everyone pastes a
single prompt and walks out with a finished, personal report.

**Everything in this folder is generic**, no private transcript content, no
specific person's data. It's safe to share, adapt, or publish. (Contrast:
`../playbook/` and `../superuser/` one directory up are one real person's private
worked example, full of real quotes, reference them for inspiration, don't copy
their content into anything you hand out here.)

## The delivery model

There is exactly **one prompt** in this workshop, `00-generate-my-report-prompt.md`,
used twice:

1. **Pre-work:** attendees paste it once before arriving. It checks their
   environment, asks a couple of quick questions, and runs all the way
   through, so any problems surface with time to fix them, not during the
   session.
2. **Presentation** (most of the time): walk the slides, no hands-on yet.
3. **The hands-on finale** (last part of the session): everyone pastes the
   same prompt again (or just reviews the report they already made), waits a
   few minutes, and has `my-ai-usage-report.html`. A few people share their
   top finding. Done.

## Start here, depending on who you are

- **Attending a live session?** You'll be sent `00-generate-my-report-prompt.md`
  as pre-work, run it before you arrive.
- **Facilitating a live session?** Read `00-facilitator-guide.md`, it has the
  30-min and 60-min agendas, timing, and pitfalls to avoid. Slides:
  `slides/workshop-slides.pptx`.
- **Working through this solo, self-paced?** Read `01` through `07` for the
  background, then run `00-generate-my-report-prompt.md` yourself to get a report.

## Structure

| File or folder | What it is |
|---|---|
| `00-generate-my-report-prompt.md` | The one prompt, run once as pre-work and again live: checks your setup and builds a finished report |
| `00-facilitator-guide.md` | Live delivery: 30-min and 60-min agendas |
| `01-why-audit-your-ai-usage.md` | The pitch: what you learn, framed as pattern-mining |
| `02-extraction.md` | Background: how Module 1 (extraction) works under the hood |
| `03-parallel-analysis.md` | Background: the fan-out multi-agent pattern |
| `04-synthesis-and-scoring.md` | Background: how findings become a scored verdict |
| `05-report-and-toolkit.md` | Background: what's in your report, and the personal playbook to build next |
| `06-systemize-it.md` | The payoff: converting your top finding into infrastructure |
| `07-appendix-other-tools.md` | Adapting extraction to ChatGPT, Cursor, or pasted logs |
| `slides/` | `slide-content.md` (source), `build_slides.py`, `workshop-slides.pptx` |
| `templates/` | The reusable assets the live prompt uses (see below) |
| `sample-data/` | A fabricated session transcript for anyone without real history |

## The templates (what the live prompt actually uses)

- `extract_template.py`: genericized extraction script (any Claude Code install)
- `analysis-agent-prompt.md`: the fan-out subagent contract
- `scorecard-rubric.md`: the habit-scoring rubric
- `report-template.html`: a self-contained, light/dark-themed report skeleton
- `CLAUDE-template.md`: a project-instructions template for turning findings into rules

## The method, in one line

```
Extract  ->  Fan-out analyze  ->  Synthesize & score  ->  Report + toolkit  ->  Systemize
(script)     (parallel agents)    (judgment)             (one HTML file)       (hooks/skills/cron)
```

The live prompt runs the first four steps for you, automatically, in one shot.
Systemizing is the one step you do yourself afterward, and it's the one that
makes the whole thing worth repeating instead of a report read once and forgotten.
