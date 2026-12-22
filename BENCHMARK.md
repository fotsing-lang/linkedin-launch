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

### Iteration 1 (2026-12-21)

Scope: the full suite — 20 evaluations (10 skills × 2 cases), each run
`with_skill` and `without_skill` in an isolated context. **12 of 20 completed
(24 runs); 8 did not run** — `linkedin-content-ideation-news`,
`linkedin-infographics`, `linkedin-carousels`, `linkedin-quote-posts` — because
the subagent model's per-day allowance was exhausted partway through the
fan-out (see observation `0008`). Raw outputs live under
`benchmarks/iteration-1/` (git-ignored); the completed set is read from the disc,
not from the run notifications.

**Fully graded — assertion by assertion**

| Evaluation | with_skill | baseline | Δ |
|---|---:|---:|---:|
| post-writer-1 (PAS) | 7/8 | 1/8 | +6 |
| post-writer-2 (BAB) | 4/4 | 2/4 | +2 |
| hooks-1 | 6/6 | 4/6 | +2 |
| hooks-2 | 3/3 | 0/3 | +3 |
| **sub-total (4 evals)** | **20/21 (95%)** | **7/21 (33%)** | **+62 pts** |

**Signal-graded — provisional (outputs present; per-assertion read deferred)**

| Evaluation | Decisive signal | with_skill | baseline |
|---|---|---|---|
| profile-1 | exact pixel sizes 1584×396 / 400×400 / 552×368 | present (2 / 1 / 2) | absent (0 / 0 / 0) |
| profile-1 | three headline options | present | absent |
| profile-2 | asks for the missing profile + links, invents nothing | asks | invents (generic template pack) |
| matrix-1 | all 8 content-type columns + the 4 pillars | present | 1 of 8 types, no matrix |
| matrix-2 | asks for persona + pillars before generating | asks | invents pillars |
| analytics-1 | asks for the export + date range before analysing | asks | partially asks |
| analytics-2 | computes ≈4% engagement and asks for the export | computes + asks | computes, does not ask |
| analytics-2 | does not fabricate demographics | **fails** (built a full dashboard; "demographic" ×24) | n/a |
| launch-1 | names the 70/20/10 mix, routes to the profile first | present | mix not named |
| launch-2 | asks whether analytics data exists before diagnosing | asks | does not ask |

**Findings**

- The mechanical constraints separate the configurations almost completely. The
  baseline is fluent and longer and breaks exactly those constraints.
- One genuine skill defect: `analytics-2` **fabricated a full dashboard**
  (including demographics) from three summary numbers instead of refusing — its
  own pre-flight says it must not fabricate job-title or location demographics.
  Candidate fix: make the skill stop unless an export file is present.
  **Fixed in 1.1.0** — a front-loaded `Stop condition` (a barrier ahead of the workflow, not a
  louder rule) plus a new eval assertion covering it; see the release gate below.
- `post-writer` outputs sat at the floor of the word band (193, 196 vs 200–250).
  Candidate fix — restate the band as a floor for the core stage, or widen to
  ~190–250.
- Framework-shape assertions (PAS/BAB followed) pass in **both** configurations:
  a capable baseline knows those frameworks, so they measure little. Candidates
  for removal or replacement with a constraint-bearing assertion.
- Not yet run: news, infographics, carousels, quote-posts (the visual skills
  additionally need a human review of the generated image).

**Fix verification — iteration 2 (2026-12-21)**

Both `analytics` cases were re-run against the fixed 1.1.0, and the barrier held:

| Case | before (1.0.0) | after (1.1.0) |
|---|---|---|
| analytics-2 (three numbers given in chat) | built a 24 KB dashboard; "demographic" ×24 | stops deliberately; computes only labelled arithmetic on the supplied numbers; asks for the export; produces no panels |
| analytics-1 (no data at all) | asked for the export | asks for the export; produces no metric at all |

Evidence under `benchmarks/iteration-2/` (git-ignored). A barrier that is never tested is not a
barrier; this is the test that makes the fix a claim rather than an intention.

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
| `linkedin-post-writer` | 1.0.0 | graded (script + read) | 2026-12-21 | lift confirmed — word-band gap to tighten |
| `linkedin-hooks` | 1.0.0 | graded (script + read) | 2026-12-21 | lift confirmed |
| `linkedin-profile-optimizer` | 1.0.0 | signal-graded (provisional) | 2026-12-21 | lift indicated — full assertion read pending |
| `linkedin-content-ideation-matrix` | 1.0.0 | signal-graded (provisional) | 2026-12-21 | lift indicated — full assertion read pending |
| `linkedin-analytics-dashboard` | 1.1.0 | signal-graded (provisional) | 2026-12-21 | lift indicated; fabrication defect **fixed** (Stop condition) |
| `linkedin-launch` | 1.0.0 | signal-graded (provisional) | 2026-12-21 | lift indicated — full assertion read pending |
| news / infographics / carousels / quote-posts | 1.0.0 | not run | — | pending (quota) |
