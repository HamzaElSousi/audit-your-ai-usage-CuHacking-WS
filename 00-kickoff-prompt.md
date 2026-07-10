# The Kickoff Prompt (Pre-Flight Check)

**Send this to every attendee at least 24 hours before the workshop, with the
instruction: "paste the prompt below into a Claude Code session (or your AI coding
tool of choice) and run it before you arrive. Bring the checklist it gives you."**

Re-run it live as the very first step for anyone who shows up without having done
this, it takes under a minute and prevents the single biggest workshop failure
mode: one broken laptop eating everyone's time while the facilitator debugs it live.

Either outcome (real data or sample data) is a **first-class path** through the rest
of the workshop, say this explicitly so nobody feels like they're doing a lesser
version.

---

## The prompt (copy everything in the box)

```
I'm prepping for a short workshop on auditing my own AI coding-assistant usage.
Before the session, run a pre-flight check and report back a clear go/no-go
checklist, don't just tell me something's wrong, tell me exactly what to do
about it. Do this now, in order:

1. TOOLING CHECK
   - What tool am I running you in right now (Claude Code CLI, an IDE extension,
     something else)? If this isn't Claude Code, say so clearly - Module 1 of the
     workshop assumes Claude Code's local session transcripts, and I'll need the
     workshop's "other tools" appendix instead.
   - Is `python3` available? Run `python3 --version`.
   - Do I have basic shell access (can you run a command and read its output)?

2. HISTORY CHECK (Claude Code only)
   - Does `~/.claude/projects/` exist? If yes, how many project folders and roughly
     how many `.jsonl` session files total? (a quick `find ~/.claude/projects -name
     "*.jsonl" | wc -l` is enough, don't read file contents yet)
   - Rate my history as: PLENTY (10+ sessions), SOME (2-9), THIN (0-1). This
     determines whether I do the hands-on exercises on my own data or the
     workshop's provided sample dataset.

3. WRITE ACCESS CHECK
   - Can you create a scratch folder (e.g. in /tmp or my home directory) and write
     a small test file into it, then confirm it's there? This catches locked-down
     or sandboxed machines before the workshop, not during it.

4. CONSENT CHECK - ask me directly, don't assume:
   - "Your session history may contain real project details, credentials-adjacent
     text, or things you'd rather not have visible on a shared screen or in a
     room with others. For the hands-on portion, do you want to (a) analyze your
     own real history, (b) use the workshop's provided sample dataset instead, or
     (c) analyze your real history but only look at outputs privately, not
     screen-share them?"
   - Whatever I answer, note it plainly in the final checklist so I don't have to
     re-decide mid-workshop.

5. REPORT
   Give me a short checklist, each line marked GO or FIX-NEEDED with the exact
   fix (e.g. "python3 missing -> install with `sudo apt install python3` (Linux)
   / `brew install python3` (Mac) / from python.org (Windows), or just use
   sample-data and skip the live-extraction step"). End with one clear line:
   "You are ready for the workshop" OR "Do this one thing before the workshop: ___".
```

---

## What a good checklist output looks like

```
GO   - Claude Code CLI confirmed
GO   - python3 3.11.4 found
GO   - ~/.claude/projects/ has 6 sessions across 3 projects (rated: SOME)
GO   - scratch write test passed (/tmp/preflight-test.txt created and read back)
GO   - consent: will use real history, will NOT screen-share raw output, only the
       final scorecard

You are ready for the workshop.
```

```
FIX-NEEDED - python3 not found on PATH
  -> Windows: install from https://python.org (check "Add to PATH" during install)
  -> then re-run this prompt to confirm

GO - ~/.claude/projects/ has 0 sessions (rated: THIN)
  -> you'll use workshop/sample-data/example-session.jsonl for all hands-on steps,
     this is expected and totally fine

Do this one thing before the workshop: install python3, then re-run this prompt.
```

## Facilitator notes

- If someone reports THIN history or declines consent, that is not a problem to
  solve live, it's exactly what `sample-data/` is for. Don't spend workshop time
  troubleshooting; just confirm they know to use the sample dataset.
- If someone's tool isn't Claude Code, point them to `07-appendix-other-tools.md`
  now, before the session, so they can adapt Module 1's extraction step in advance.
- Keep a mental headcount of real-data vs. sample-data attendees before you start, it changes nothing about delivery, but it's useful context for Q&A.
