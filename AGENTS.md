# LinkedIn Launch — agent instructions

This repository is a set of skills for building and improving a LinkedIn presence.
This file is the single-file entry point for agents that do not discover skills from
a directory.

## What to do

1. Load the orchestrator first: read [`skills/linkedin-launch/SKILL.md`](skills/linkedin-launch/SKILL.md).
   It explains the system, routes a request to the right skill, and sequences the
   end-to-end workflow.
2. Read the specific skill's `SKILL.md` for the task at hand, then its
   `references/prompt.md` for the exact instructions to follow.
3. If the user has a brand config at `.linkedin-launch/config.md`, read it before running
   any skill; if it does not exist, run the orchestrator's intake first.

## The skills

| Skill | Path |
|---|---|
| linkedin-launch (orchestrator) | `skills/linkedin-launch/SKILL.md` |
| linkedin-profile-optimizer | `skills/linkedin-profile-optimizer/SKILL.md` |
| linkedin-content-ideation-news | `skills/linkedin-content-ideation-news/SKILL.md` |
| linkedin-content-ideation-matrix | `skills/linkedin-content-ideation-matrix/SKILL.md` |
| linkedin-hooks | `skills/linkedin-hooks/SKILL.md` |
| linkedin-post-writer | `skills/linkedin-post-writer/SKILL.md` |
| linkedin-infographics | `skills/linkedin-infographics/SKILL.md` |
| linkedin-carousels | `skills/linkedin-carousels/SKILL.md` |
| linkedin-quote-posts | `skills/linkedin-quote-posts/SKILL.md` |
| linkedin-analytics-dashboard | `skills/linkedin-analytics-dashboard/SKILL.md` |

Supporting playbook: `docs/content-strategy.md`, `docs/copy-frameworks.md`,
`docs/visual-specs.md`.

## Rules

- Never publish AI text that the user has not agreed with. Drafts are drafts.
- Keep the user's data private: brand specifics belong in `.linkedin-launch/config.md`,
  which is git-ignored and never committed.
- Follow each skill's own pre-flight check before delivering output.
