# Module 5: Systemize It (the payoff)

**Goal:** convert your top findings from "written down" into "automatically
enforced." This is the part that makes the whole exercise worth repeating
instead of a one-time nice report you never look at again.

**This module is action you take after the workshop.** Your report already
named your highest-priority finding, this is what to do with it.

## The core idea

A rule that lives only in your memory, or only in a chat message, gets
forgotten under time pressure, that's usually why it showed up as a repeated
finding in the first place. The fix is to move it one level down the
enforcement stack:

```
"I should remember to..."                    weakest, depends on willpower every time
        down to
written in a project's instructions file     the AI reads it, but can still miss it
        down to
a hook or automated check                    runs whether anyone remembers or not
        down to
a scheduled agent                            runs even if you forget the task exists
```

Move each finding as far down this stack as it's worth the setup cost.

## Three concrete conversions, worked in general form

**A repeated correction becomes a hook.** If you find yourself correcting the
same behavior across multiple sessions (for example "don't do X without
confirming," "always check Y before finishing"), that's a candidate for an
automated hook that fires on the relevant event (before a risky command, when a
session starts, when context compacts) instead of a rule you have to remember
to restate. See `superuser/03-global-hooks.md` for one real, worked example, not
reproduced here, follow the pointer rather than copying someone else's specific
rules verbatim, write hooks for your own repeated corrections.

**A repeated manual task becomes a skill.** If you find yourself typing out the
same multi-step request by hand across projects (a doc pipeline, a setup
checklist, a review format), that's worth writing once as a reusable skill or
command instead of re-explaining it every time. See `superuser/04-skill-authoring.md`
for the anatomy of a minimal skill file.

**A repeated check you keep forgetting to run becomes a scheduled agent.** If a
finding is "I should review X periodically but never actually do it," that's a
candidate for a scheduled job (cron, or your tool's scheduled-agent feature)
that runs the check and reports back on its own cadence. See
`superuser/02-scheduled-agents.md` for a worked pattern, including the caveat
that scheduled jobs only fire while your machine is on, pick a cadence and a
check that tolerate that.

## Do this one thing now

Open your report, find the single highest-priority finding, and take it one
full step down the enforcement stack today, not "sometime." Concrete beats
aspirational: "add this line to CLAUDE.md now" beats "think about it later."

## The close

The report is not the deliverable. The system is. A report you read once and a
system that keeps working after you've forgotten you built it are very
different outcomes from the same short session mining your own history. See
`05-report-and-toolkit.md` for the rest of the personal toolkit, and
`superuser/` for a fully worked example of what "all the way systemized" looks
like in practice.
