# Benchmark report — LinkedIn Launch

**Status: scaffold.** No evaluation has been run yet. This file defines the method and holds
the results once a run happens; until then it is deliberately empty. Do not treat an empty
table as a passing result.

## What this is

The evaluation report for the skill set. Its job is to answer one question per skill: **does
the skill make an agent better at the task than no skill at all?** A skill that does not
clear that bar is context-window cost with no payoff.

The test cases themselves live beside each skill, at `skills/<name>/evals/evals.json`, in the
open-standard format (prompt, expected output, atomic assertions — one criterion each).

## Method

For every skill:

1. Run each case **twice, in isolated context**:
   - `with_skill` — the skill loaded.
   - baseline — `without_skill`, or `old_skill` (a snapshot of the previous version) when
     improving an existing skill.
2. Grade each atomic assertion **PASS/FAIL with cited evidence** — quote the output, do not
   give the benefit of the doubt. Mechanical assertions (character limits, line counts,
   presence of a CTA) should be checked by a script; judgement assertions by a reviewer.
3. Record tokens and duration per run.
4. Aggregate into a pass-rate **delta** plus the cost delta: a skill that adds seconds but
   lifts the pass rate is worth it; one that doubles tokens for a point or two is not.
5. **Human review** each case's output. This is mandatory for the visual skills — an
   infographic or carousel is graded on what the image looks like, which no assertion over
   the prompt text can capture — and for prose quality, which is not fully decomposable.

Any harness that can load a skill can run this; the open-standard `skill-creator` automates
the runs, grading and aggregation.

## Results

### Iteration 1 — pending

| Skill | Cases | with_skill pass | baseline pass | Δ pass | Δ tokens | Δ time | Human review |
|---|---:|---:|---:|---:|---:|---:|---|
| linkedin-launch | 2 | — | — | — | — | — | — |
| linkedin-profile-optimizer | 2 | — | — | — | — | — | mandatory |
| linkedin-content-ideation-news | 2 | — | — | — | — | — | — |
| linkedin-content-ideation-matrix | 2 | — | — | — | — | — | — |
| linkedin-hooks | 2 | — | — | — | — | — | — |
| linkedin-post-writer | 2 | — | — | — | — | — | — |
| linkedin-infographics | 2 | — | — | — | — | — | mandatory |
| linkedin-carousels | 2 | — | — | — | — | — | mandatory |
| linkedin-quote-posts | 2 | — | — | — | — | — | mandatory |
| linkedin-analytics-dashboard | 2 | — | — | — | — | — | — |

## Iterating

After a run, feed three signals back into the skill — failed assertions, human-review
comments, and the execution transcript (why the agent went off track) — and revise. Prioritise
cases where `with_skill` passes and the baseline fails: that is where the skill is clearly
adding value. Remove assertions that pass in both configurations; they inflate the score
without measuring anything. Repeat, writing a new `iteration-N` section.

## Release gate

A skill is release-ready when its cases pass with the skill and fail without it, every failed
assertion has been addressed or explained, and a human has reviewed the outputs. Record the
sign-off here:

| Skill | Version | Reviewed by | Date | Verdict |
|---|---|---|---|---|
| — | — | pending | — | not yet run |
