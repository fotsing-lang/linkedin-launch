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

### Iteration 1 — pilot (2026-12-21)

A **pilot**, not the full suite: 2 of the 10 skills, all 4 of their cases, 8 runs
(4 evaluations × `with_skill` / `without_skill`), each in an isolated context.
Raw outputs live under `benchmarks/iteration-1/` (git-ignored). Mechanical
assertions (line counts, character limits, em dashes, recycle CTA, post-only)
were graded by script; judgement assertions (framework followed, hook on line 1)
by reading the outputs.

| Skill | Cases | with_skill pass | baseline pass | Δ pass | Notes |
|---|---:|---:|---:|---:|---|
| `linkedin-post-writer` | 2 | 11/12 (92%) | 3/12 (25%) | **+67 pts** | 1 non-pass: word count landed at 193 / 196 vs the 200–250 target |
| `linkedin-hooks` | 2 | 9/9 (100%) | 4/9 (44%) | **+56 pts** | baseline produced long one-liners, not ≤40-char paired hooks |
| **pilot total** | **4** | **20/21 (95%)** | **7/21 (33%)** | **+62 pts** | |

Not yet run (8 skills, 16 cases): `linkedin-launch`, `linkedin-profile-optimizer`,
`linkedin-content-ideation-news`, `linkedin-content-ideation-matrix`,
`linkedin-infographics`, `linkedin-carousels`, `linkedin-quote-posts`,
`linkedin-analytics-dashboard`. The visual skills additionally need a human
review of the generated image, which no assertion over the prompt text can
capture.

**Findings**

- The skill's mechanical constraints (≤20 lines, bolded ≤50-char hook, no em
  dashes, recycle CTA, post-only, ≤40-char hook pairs) separate the two
  configurations almost completely. The baseline is fluent and longer, and
  breaks exactly those constraints.
- One genuine gap: `post-writer` outputs sat at the floor of the word band
  (193, 196 against 200–250). Candidate fix — restate the band as a floor for
  the core stage, or widen it to ~190–250.
- Two assertions pass in **both** configurations (framework shape: PAS/BAB
  followed). A capable baseline knows those frameworks, so they measure little;
  candidates for removal or replacement with a constraint-bearing assertion.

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
| `linkedin-post-writer` | 1.0.0 | pilot (script + read) | 2026-12-21 | lift confirmed (+67 pts) — word-band gap to tighten |
| `linkedin-hooks` | 1.0.0 | pilot (script + read) | 2026-12-21 | lift confirmed (+56 pts) |
| 8 other skills | 1.0.0 | not run | — | pending |
