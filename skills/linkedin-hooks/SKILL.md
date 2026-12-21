---
name: linkedin-hooks
description: Writes scroll-stopping LinkedIn hook variations — a distinct opening line (40 characters, no question) followed by a contrasting bold opinion — using digits, first-person phrasing and tension. Use when someone needs a hook, an opening line, a first line, or a stronger first line for a LinkedIn post, and wants several options to choose from.
license: MIT
metadata:
  source_prompt: "Prompt 4"
  version: "1.0.0"
  inputs: "One post topic."
  outputs: "Multiple hook variations, each a <=40-character opening line plus a contrasting <=40-character bold opinion."
---

# Captivating Hooks

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

Hooks are the single biggest lever on a post. The most common failure is a hook that is
either too long or not exciting enough. This skill fixes both.

## When to run

Whenever a post needs a first line — before drafting the body with `linkedin-post-writer`,
or to rescue a post that is not landing.

## Input

The **topic** of the post. Read from `config.md` if relevant, otherwise ask. One topic per
run (you can run it several times).

## What to produce

For the topic, produce hook **variations**, each made of two lines:

- **Opening line** — a distinct opening line, **maximum 40 characters**, with **no
  questions**, that immediately draws the reader in.
- **Bold opinion** — line two, a bold opinion that **contrasts with** the opening line,
  also **maximum 40 characters**.

Rules across the variations:

- Include **"How I"** and **"I"** statements.
- Add **numbers and metrics**.
- Make them **as clickbait as the truth allows** — tension, but never a false claim.

## Why it works

Strong hooks use digits, quotation marks, brackets, and a first-person point of view.
"**I replaced 50 people with Claude**" grabs attention. "How AI is changing team
structures" does not.

## Pre-flight before delivering

- [ ] Every opening line is ≤ 40 characters and contains no question.
- [ ] Every bold opinion contrasts with its opening line and is ≤ 40 characters.
- [ ] Each variation uses "I" / "How I" phrasing.
- [ ] Numbers or metrics appear where they strengthen the hook.
- [ ] No invented stat — every number is true or is a placeholder flagged for the user.
- [ ] Multiple distinct variations are offered, not one.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete prompt to run. **Read it before producing output.**
