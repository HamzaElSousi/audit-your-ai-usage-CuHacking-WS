# Facilitator Guide

Two agendas, pick one based on your slot. Both follow the same shape: a
presentation for most of the time, then one hands-on finale at the very end
where everyone runs a single prompt and gets a finished report. There is no
interleaved hands-on during the presentation, keep the room listening and
watching the slides until the finale.

There is exactly **one prompt** in this workshop: `00-generate-my-report-prompt.md`.
Both agendas assume it was sent as pre-work and attendees ran it once already,
so any environment problems surfaced before the session, not during it. If
someone shows up without having run it, hand them `sample-data/` and move on,
don't debug live.

Slides: `slides/workshop-slides.pptx` (import into Google Slides via File then
Import slides, or open directly in PowerPoint/Keynote). Slide numbers below
match the deck.

---

## 60-minute agenda

| Time | Slides | Segment |
|---|---|---|
| 0 to 5 | 1 to 4 | Why this matters, what you'll walk away with, pre-flight check-in |
| 5 to 15 | 5 to 7 | Module 1: extraction, what's in a transcript, what happens under the hood |
| 15 to 25 | 8 to 11 | Module 2: the fan-out pattern, the shape (diagram), the contract, how multiple agents run at once |
| 25 to 35 | 12 to 14 | Module 3: synthesis, the scorecard rubric, the scoring rule |
| 35 to 42 | 15 to 16 | Module 4/5: systemize it, the enforcement ladder |
| 42 to 55 | 17 to 18 | **Hands-on finale**: paste the one prompt (`00-generate-my-report-prompt.md`), wait, review your own report |
| 55 to 60 | 19 | Share what you got, questions, wrap-up |

## 30-minute lightning agenda

| Time | Slides | Segment |
|---|---|---|
| 0 to 3 | 1 to 4 | Why this matters, pre-flight check-in (fast) |
| 3 to 8 | 5 to 11 | Modules 1 and 2, condensed: extraction and fan-out concept only, skip the deep dives |
| 8 to 12 | 12 to 16 | Modules 3 to 5, condensed: scorecard, scoring rule, enforcement ladder |
| 12 to 22 | 17 to 18 | **Hands-on finale**: paste the one prompt, wait, quick peek at the report |
| 22 to 30 | 19 | One or two volunteers share, wrap-up |

Presentation content beyond what fits (the deeper reasoning in modules `02`
through `06`) is explicitly take-home reading in the 30-minute version. Say so
out loud so nobody feels shortchanged.

---

## Running the hands-on finale

This is the only hands-on portion, one prompt, one deliverable, then some
people share. Walk through it exactly like this:

1. Tell everyone to open `00-generate-my-report-prompt.md` again, the same
   file from pre-work, copy the prompt block, and paste it into their AI
   coding tool. Running it from inside the `workshop/` directory matters, the
   relative paths depend on it.
2. They answer the 2 to 3 quick questions it asks (real data or sample data,
   anything to skip, whether the final report should show quotes). After that
   it runs on its own.
3. **Budget 3 to 5 minutes of wall-clock wait.** Don't start this with 2
   minutes left on the clock. Use the wait time for a quick Q&A or to recap
   the enforcement ladder while people watch their own agents work.
4. Once `my-ai-usage-report.html` exists, everyone opens it locally in a
   browser. Give them a minute to actually read their own scorecard.
5. Ask for 2 or 3 volunteers to share their single highest-priority finding
   out loud, scores and counts are always fine to share, verbatim quotes are
   the sharer's choice only, never assumed.

---

## Discussion prompts (use whichever fit the room)

- "What's the pattern you already suspect you'll find before you even see the report?"
- "Which finding would embarrass you least to say out loud?" (breaks the ice
  on sharing without demanding anyone reveal something private)
- "If you only systemized one finding this week, which would pay off fastest?"

## Pitfalls to actively prevent

1. **Don't let the finale run out of time.** It needs a real 3 to 5 minute
   window plus a few minutes to read the result, protect that time from the
   start, it's the entire point of the workshop.
2. **Don't let the evidence rule slide.** The prompt already enforces "every
   claim needs a quote or a count," if someone's report looks generic, that's
   a sign their session re-ran without enough history, point them to
   `sample-data/` or a second real project.
3. **Don't let one setup problem eat the room's time.** If someone's
   environment broke despite running the prompt as pre-work, hand them
   `sample-data/` and keep moving, help them one on one after, not during.
4. **Privacy first, always.** Nobody screen-shares raw transcript content.
   Scores and high-level findings are shareable, raw quotes are the
   individual's choice, never assumed or requested.
5. **Don't over-promise the 30-minute version.** It's a guided tour plus a
   real deliverable, not a deep dive. Say this explicitly at the start.
