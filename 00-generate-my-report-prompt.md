# The One Prompt: Run It Once, Get Your Report

This is the entire workshop in one prompt. There's only ever this one thing to
paste, no separate setup prompt to remember. It checks your environment,
asks a couple of quick questions, then works end to end on its own until your
report is ready.

Use it twice, same prompt both times:

1. **Before the workshop (pre-work):** paste it once so any environment
   problems surface with time to fix them, not during the session. If it
   completes, great, you'll already have a report, that's fine.
2. **During the hands-on finale:** paste it again (or just review the report
   you already made). Either way, it's the same prompt.

Run it from inside the `workshop/` directory, so the relative paths to
`templates/` resolve.

---

## The prompt (copy everything in the box)

```
Run a complete audit of my own AI coding-assistant usage and hand me back a
finished report. Work through this autonomously end to end. Only stop to ask
me the questions in Step 1, then don't check in again until my report is ready.

STEP 1: Quick check, then ask me
First, quickly check this yourself, don't ask me: is python3 available, does
~/.claude/projects exist and roughly how much history is there (rate it
PLENTY for 10+ sessions, SOME for 2 to 9, THIN for 0 or 1), and can you create
a scratch folder and write a file to it to confirm write access. Note any
problems and how to fix them (for example, no python3 found, here's how to
install it, or use the sample dataset instead).

Then ask me, briefly, using multiple-choice where you can:
  a. Real history or the sample dataset? (recommend sample-data/*.jsonl if my
     history came back THIN, or if I'd rather not analyze my real sessions
     right now, otherwise recommend real data)
  b. Any projects you should skip entirely?
  c. Should the final report show verbatim quotes from my messages, or only
     scores and counts with no quoted text? Either is fine, just confirm.
Wait for my answers before doing anything else.

STEP 2: Extract
Run templates/extract_template.py against ~/.claude/projects (or sample-data/
if I chose that) into a fresh folder, e.g. ./my-digests. Show me the one-line
summary it prints per project.

STEP 3: Analyze
Look at how much came back. If it's one small project, analyze it yourself
directly. If there's more than one project or a lot of sessions, split the
work across parallel subagents (your Task or Agent tool, one per project or
time range) using the contract in templates/analysis-agent-prompt.md, read
that file first and follow its rules exactly, especially: every claim needs a
quote or a count, or it gets dropped. Launch them and wait for all of them to
finish before moving on.

STEP 4: Score
Using templates/scorecard-rubric.md, pick the 5 to 7 dimensions the findings
actually support (skip any with no evidence) and score each out of 10 with a
one-line "because" justification. If the history spans enough time, tag each
as improving, flat, or slipping.

STEP 5: Build my report
Fill templates/report-template.html with these real scores and findings
(respect my answer to 1c on whether to include quotes) and save it as
./my-ai-usage-report.html. Then, in the chat, give me a short spoken-summary
version: my top 3 strengths, my top 3 costs, and the single highest-priority
thing worth systemizing, so I have something to read out if I want to share it.

Do not ask me anything else after Step 1. Tell me clearly when
my-ai-usage-report.html is ready and where it is.
```

---

## What to expect

- Step 1 takes a few seconds. Steps 2 to 5 run on their own, typically **3 to 5
  minutes** depending on how much history is being analyzed. Nothing to do but wait.
- The output is a single self-contained HTML file, open it in any browser.
- The chat also gets a short spoken-summary version, useful for the "some
  people share what they got" part without opening the file on a shared screen.

## Facilitator notes

- Send this same prompt as pre-work at least a day ahead, with the instruction
  "run this before the workshop." There is no separate setup step to send,
  just this one file, run early.
- Budget the wall-clock wait into your timing (see `00-facilitator-guide.md`),
  don't schedule the live run with only a minute or two left.
- If someone's environment wasn't checked ahead of time and Step 1 or 2 fails,
  hand them `sample-data/` and have them restate their Step 1 answers with
  option (a) sample data. Don't debug live.
- Sharing is opt-in and scores/counts only unless someone chooses to show more.
  Nobody should feel pressured to reveal a raw quote they'd rather keep
  private, that's exactly what the 1c question is for.
- If you want to understand or customize what actually happened under the
  hood, the workshop's numbered modules (`02` through `06`) explain each step
  this prompt just did automatically.
