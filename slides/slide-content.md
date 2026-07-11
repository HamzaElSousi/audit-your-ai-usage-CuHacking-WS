# Workshop Slide Deck: Source of Truth

Format read by `build_slides.py`. Each slide starts with `## Slide N: Title`, then:

- `Type:` one of `title, section, statement, cards, checklist, content, terminal,
  diagram, ladder, grid` (default `content`, a plain working slide with bullets)
- `Eyebrow:` small tracked label shown above the title
- `- ` bullet lines. For `cards`, `checklist`, `grid`, and `ladder`, write each as
  `Label: description` (split on the first colon); the layout renders label and
  description differently. `diagram` and `terminal` slides render bespoke content;
  their bullets (if any) are used as a caption line.
- `Notes:` everything after this line, until the next slide heading, is the
  speaker note.

Edit this file, then re-run `python3 build_slides.py` to regenerate
`workshop-slides.pptx`. Slide numbers match `../00-facilitator-guide.md`.

Delivery model: slides 1 to 16 are the presentation, no hands-on during this
part. Slides 17 to 18 are the single hands-on finale, everyone pastes one
prompt and gets a report. Slide 19 closes.

---

## Slide 1: Audit Your Own AI Usage
Type: title
Eyebrow: A WORKSHOP
- Turn your own session history into a scored report, and a system that keeps working after today.
Notes:
Welcome. State the format up front: a presentation first, then one hands-on finale at the end where everyone gets a real report. There is only one prompt in this whole workshop. If anyone hasn't run it yet as pre-work, point them to the sample dataset now so they're not blocked later.

## Slide 2: You Already Have the Data
Type: statement
Eyebrow: WHY THIS MATTERS
- Every session with your AI coding assistant is logged.
- Nobody looks at it. That's what today changes.
Notes:
This is pattern-mining, not judgment. Say this explicitly, most people find a real mix of genuine strengths and a small number of expensive repeated habits, not an indictment.

## Slide 3: What You'll Walk Away With
Type: cards
Eyebrow: WHY THIS MATTERS
- A scored report: backed by your own quotes and counts, not vibes
- A personal playbook: what to keep, what to fix, in your own words
- One automation: a fix that runs on its own, not one you have to remember
Notes:
Preview the shape: extract, fan-out analyze, synthesize and score, report and toolkit, systemize. Don't over-explain yet, each gets its own module. Also preview: they get all of this from one prompt at the end, no manual steps required.

## Slide 4: Ready to Go?
Type: checklist
Eyebrow: PRE-FLIGHT
- The one prompt, already run once: tooling and history checked ahead of time
- Real data or sample data: both are first-class paths today
- One prompt at the end gets you a finished report: nothing to build by hand
Notes:
Quick show of hands: real data vs sample data. Confirm nobody is stuck, that's the whole point of sending the prompt as pre-work. If someone is stuck, hand them sample-data/ and move on, don't debug live.

## Slide 5: Extraction
Type: section
Eyebrow: MODULE 1
- Turn raw session history into small, structured digest files.
Notes:
Set up why this is its own step: context budget (too much data to read directly) and privacy (you don't want raw transcripts read verbatim by anything, including yourself on a shared screen). This step runs automatically later, no one does it by hand.

## Slide 6: What's in a Transcript
Type: terminal
Eyebrow: MODULE 1 · EXTRACTION
- # one JSON object per line
- {"type": "user", "message": "...", "timestamp": "..."}
- {"type": "assistant", "tool_use": "Edit", "input": {...}}
- {"type": "permission-mode", "permissionMode": "plan"}
- $ the script turns this into counts and quotes, never a raw dump
Notes:
Briefly show the actual JSONL shape. Keep this slide light, it's here to demystify the data, not to be run live.

## Slide 7: What Happens When You Run It
Type: terminal
Eyebrow: MODULE 1 · UNDER THE HOOD
- $ python3 templates/extract_template.py ~/.claude/projects ./my-digests
- OK my-project: 42 user msgs, 6 sessions, 1 interruption
- Digests written to ./my-digests
Notes:
This is what the live prompt runs automatically at the end, on its own, nothing to type here during the presentation. Explain what the numbers mean so the report makes sense later.

## Slide 8: The Fan-Out Pattern
Type: section
Eyebrow: MODULE 2
- One long analysis pass drifts or runs out of room. Parallel, narrow agents don't.
Notes:
This is the single most reusable pattern in the whole method, it generalizes far beyond this workshop (codebase audits, competitive research, log triage).

## Slide 9: The Shape
Type: diagram
Eyebrow: MODULE 2 · FAN-OUT PATTERN
- Slices should never need to talk to each other mid-analysis.
Notes:
Give an example of a good slice split (by project, or by time range) vs a bad one (something that needs cross-slice context).

## Slide 10: The Contract
Type: checklist
Eyebrow: MODULE 2 · NON-NEGOTIABLE
- Exact input files: every time, nothing extra
- A fixed output structure: so findings are mergeable later
- Evidence or drop: every claim needs a quote or a count, or it's cut
Notes:
This rule is what keeps the whole method honest, and it's baked directly into the live prompt everyone runs later.

## Slide 11: Many Agents at Once
Type: content
Eyebrow: MODULE 2 · UNDER THE HOOD
- The live prompt decides how many agents to launch based on how much history you have
- One project, one agent. Several projects or a lot of sessions, several agents in parallel
Notes:
This is automatic, nobody writes an agent prompt by hand today. It runs in the background for a few minutes during the hands-on finale.

## Slide 12: Synthesis and Scoring
Type: section
Eyebrow: MODULE 3
- Findings become a small number of scored, prioritized verdicts.
Notes:
Contrast: extraction is mechanical, fan-out is parallelizable, synthesis is where judgment lives, deciding what's load-bearing. The live prompt does this step too.

## Slide 13: The Scorecard Rubric
Type: grid
Eyebrow: MODULE 3 · PICK 3 TO 9
- Kickoff quality: does the opening state goal and constraints?
- Planning discipline: consistent, or only when asked?
- Verification habits: checked, or taken on faith?
- Tooling leverage: used, or rebuilt from scratch?
- Session hygiene: clean handoffs, or context collapse?
- Scope control: one thing at a time, or everything bundled?
- Correction durability: fixed for good, or repeats?
Notes:
Full rubric is templates/scorecard-rubric.md. Emphasize: a score with no evidence behind it isn't a score, it's a guess, and the live prompt is instructed to skip dimensions it can't support.

## Slide 14: The Scoring Rule
Type: statement
Eyebrow: MODULE 3 · SCORING
- Dimension, score out of 10, because the evidence says so.
- If it can't finish "because," it doesn't belong in your report.
Notes:
Flat findings are usually highest priority, nothing is correcting them on their own. This sets up the systemize module perfectly.

## Slide 15: Systemize It
Type: section
Eyebrow: MODULE 4 · 5 · THE PAYOFF
- The report is not the deliverable. The system is.
Notes:
This is the thesis of the whole workshop. Land it clearly before showing the ladder.

## Slide 16: The Enforcement Ladder
Type: ladder
Eyebrow: MODULE 5 · SYSTEMIZE
- Remember: depends on willpower every time
- Write it down: in your project instructions
- Automate it: a hook or check that runs on its own
- Schedule it: runs even if you forget it exists
Notes:
Walk through one worked example at whatever depth fits your remaining time, a real hook, skill, or scheduled job. Never reproduce someone else's private data, describe the pattern generically if needed. This is the last presentation slide before the hands-on finale.

## Slide 17: Get Your Report
Type: terminal
Eyebrow: HANDS ON · NOW
- # open 00-generate-my-report-prompt.md and copy the prompt
- # paste it into your AI coding tool, run it from inside workshop/
- # answer the 2 or 3 quick questions it asks
- $ then wait, about 3 to 5 minutes, that's the whole hands-on part
Notes:
This is the only hands-on portion of the workshop. Everyone pastes the same prompt. It runs extraction, fan-out analysis, scoring, and builds my-ai-usage-report.html on its own. Use the wait time for quick Q&A.

## Slide 18: Read It, Share It If You Want
Type: checklist
Eyebrow: HANDS ON · YOUR REPORT
- Open my-ai-usage-report.html in your browser
- Read your top strength and your top cost
- Share your single highest-priority finding out loud, if you're comfortable
Notes:
Scores and counts are always fine to share, verbatim quotes are the individual's choice, never assumed. Ask for 2 or 3 volunteers.

## Slide 19: Questions?
Type: section
Eyebrow: WRAP-UP
- Full background reading: modules 02 through 06 in the workshop folder
- Systemize your top finding this week: 06-systemize-it.md
Notes:
Point people to the workshop directory structure so they know where everything lives after today. Thank the room.
