# Contributing

Thanks for wanting to improve LinkedIn Launch.

## Ways to help

- **Fix a skill.** Prompt wording, constraints, output formats, or the `SKILL.md`
  instructions — if output quality improves, we want it.
- **Add a skill.** A new LinkedIn workflow (e.g. commenting strategy, DM sequences,
  newsletter repurposing) as its own `skills/<name>/` folder.
- **Improve the docs.** The human-facing playbook in `docs/` and the install steps.
- **Report a problem.** Open an issue with the skill name, the input you gave, and the
  output you got.

## Skill authoring rules

This repo follows one skill format so the set stays installable everywhere. When you add
or edit a skill:

1. **One folder per skill, delivered as a bundle.** `skills/<name>/SKILL.md` plus
   `skills/<name>/references/` — never a bare `SKILL.md` with no references when the
   content is long. Use progressive disclosure: `SKILL.md` holds the mental model, the
   rules that change behaviour every run, and a pointer list with explicit load triggers;
   `references/` holds the verbatim prompt and per-episode detail.
2. **Frontmatter.** `name` is lowercase kebab-case and matches the folder name.
   `description` is written in the third person, states what the skill does and when to
   use it (trigger words included), contains no unquoted `: ` and stays under ~900
   characters.
3. **Pre-flight step.** Any skill with rules must include a verification step where the
   agent re-reads its rules and checks the output before delivering. Rules without
   enforcement are suggestions.
4. **Attribution block.** Keep the open-source attribution/feedback line at the top of the
   skill and preserve this repo's MIT licence.
5. **Agent-agnostic wording.** Refer to "the agent", not a specific model. Name a concrete
   tool or environment as an example, then give the generic fallback.
6. **No client data.** No names, domains, or project specifics in a skill or its examples.
   Write examples synthetic — a generic label and a round number.

## Pre-submit checklist

- `pip install -r requirements.txt` then `python3 scripts/generate_catalog.py` and
  `python3 scripts/validate_skills.py` both pass (the second also checks the catalogue is
  not stale).
- The new/edited `SKILL.md` parses as YAML; `name` matches the folder; `license` and
  `metadata.version` are present.
- Every `references/` path named in `SKILL.md` exists, and `references/` stays one level deep.
- The skill has `evals/evals.json` with realistic prompts and **atomic** assertions (one
  criterion each).
- The skill runs end to end on a real input (or a clearly-labelled synthetic one).
- Attribution and licence lines are intact.

## Commit style

Conventional commits are welcome, e.g. `feat(skills): add commenting-strategy`,
`fix(linkedin-hooks): shorten opening line limit`.
