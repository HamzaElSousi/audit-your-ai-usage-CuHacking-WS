# Module 2: The Fan-Out Analysis Pattern

**Goal:** turn digest files into evidence-backed findings, using parallel AI agents
instead of one long, drifting analysis pass.

**In the live workshop, this step runs automatically** as Step 3 of the single
prompt in `00-generate-my-report-prompt.md`, it decides on its own whether your
history needs one agent or several in parallel. This module explains the pattern
so you understand (and can adapt) what just ran on your behalf.

## Why fan-out instead of "just ask one AI to analyze everything"

One long analysis pass over a large digest set has two failure modes: it runs out
of context before finishing, or it starts summarizing instead of citing evidence
once it's skimming rather than reading closely. Splitting the work into parallel,
narrowly-scoped agents fixes both, each agent reads less and is held to a
stricter contract.

This is also the single most reusable multi-agent pattern in agentic AI work,
covered in full generality (with other use cases) in
`superuser/05-fanout-fanin-pattern.md`. This module is the version specific to
this workshop's task.

## The shape

```
        digest files (from Module 1)
                  |
      +-----------+-----------+
      v           v           v
  Agent A     Agent B     Agent C      (each reads one slice: one project,
      |           |           |         or one time range, same strict contract)
      +-----------+-----------+
                  v
         structured findings          (this is what Module 3 works from)
```

## The contract every fan-out agent gets (non-negotiable)

1. **Exact input files.** Tell it precisely which digest files to read, nothing else.
2. **Required output structure.** The same headings every time (see
   `templates/analysis-agent-prompt.md`), so findings from different agents can be
   merged without re-reading everything yourself.
3. **Evidence-or-drop rule.** "Every claim needs a quote or a count from the
   files. If you can't support it, drop it." This is the rule that keeps the whole
   method honest, without it, you get generic advice indistinguishable from a
   listicle.

## How to slice the work

Pick slices that don't need to talk to each other mid-analysis:
- By project, if you use multiple projects or repos
- By time range, for example first half versus second half of your history,
  which also surfaces whether you're improving or not
- By theme (prompting patterns versus tooling usage), only if your history is
  large enough that one pass per project is still too much

If a slice depends on another slice's output, it's not a fan-out, do it after
synthesis instead.

## What comes back

Each agent should return: a short project or slice context, findings grouped by
category (prompting, workflow, tooling, or whatever categories fit the task),
each finding tagged as a strength or a cost, with quotes and counts, and, where
the data spans enough time, a note on whether the pattern is improving, flat, or
worsening. That structure is exactly what Module 3 turns into a score.
