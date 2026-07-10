# Module 4: The Report, and Your Personal Toolkit

**Goal:** understand what your report is built from, and how to go further with
a personal toolkit that changes how you work starting now.

**In the live workshop, your report already exists.** Step 5 of the single
prompt in `00-generate-my-report-prompt.md` filled `templates/report-template.html`
with your real scores and findings and saved it as `my-ai-usage-report.html`.
This module explains what's inside it, and what's worth building next, on your
own time, using the same templates.

## What's in your report

`templates/report-template.html` is a single-file report: a scorecard (tile grid
with meter bars per dimension), evidence-quote "finding cards" split into
strengths and costs, and a session-ledger table if the raw numbers are useful.
It's plain HTML and CSS, open it in a browser, no build step, no server.

**Design notes baked into the template** (worth keeping if you customize it):
- Colors and type are defined once as CSS custom properties (`:root { --accent: ... }`)
  and both a light and dark theme are provided, components reference the
  variables rather than a hardcoded color, so the whole report re-themes from one place.
- Every claim in a finding card has a quote or a count next to it, keep that
  structure in place even if you edit the content, it's what makes the report
  trustworthy on a second read, including your own, months later.

## The personal toolkit (the "playbook"), for after the workshop

Your report is a snapshot. A short, personal reference you'll actually reread
turns it into a habit change. Four pieces, each answering a different question:

1. **A practices doc.** Your top habits to keep or fix, ordered by how much
   they're costing you (straight from your report's ranking), each with the
   evidence that earned its spot. Not generic advice, specifically your patterns.
2. **A prompt-patterns doc.** Do and don't examples pulled from your own
   messages, paired: the vague version you actually wrote, next to an upgraded
   version. Seeing your own words next to a better phrasing sticks better than
   generic tips.
3. **A session checklist.** Before, during, and after steps that encode your
   fixes as habits, for example "state goal, constraints, and process before
   starting," "verify before calling it done," "write a handoff before ending a
   long session."
4. **A project-instructions template.** `templates/CLAUDE-template.md`. The key
   lesson behind this whole method: a rule stated once in a chat gets
   forgotten, a rule written into the project's instruction file gets followed.
   Move your top 3 to 5 fixes from your report into that file's constraints and
   workflow sections, in every project you touch next.

## Next

Module 5 is the part most people skip and the part that actually matters long
term: turning the toolkit's rules from prose into infrastructure that enforces
itself.
