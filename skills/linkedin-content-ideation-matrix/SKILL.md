---
name: linkedin-content-ideation-matrix
description: Generates dozens of evergreen LinkedIn content ideas by mapping the user's content pillars (Y axis) against eight content types (X axis) — actionable, motivational, analytical, contrarian, observation, X vs Y, present vs future and listicle — into a matrix table with one specific idea per cell. Use when someone needs post ideas from their own expertise, a content calendar, or a bank of evergreen topics to draw from.
license: MIT
metadata:
  source_prompt: "Prompt 3"
  version: "1.0.0"
  inputs: "A detailed description of who the user is and what they discuss, plus three to four content pillars."
  outputs: "A content matrix: pillars as rows, eight content types as columns, one specific idea per cell."
---

# Content Ideation — Part 2: the content matrix

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

Where the news scan (Part 1) surfaces what is happening *out there*, this generates ideas
from the user's **own expertise**. Like any content bank, this suits lower-frequency,
richer planning — do not treat this matrix output as something to publish all at once.

## Input

Two things are needed:

1. **Who the user is, what they do, and what they like to discuss** — at least two
   paragraphs, super detailed. The more detail, the more relevant the ideas. Pull from
   `.linkedin-launch/config.md` and expand with the user.
2. **Content pillars** — the three to four topics they want to be known for (the Y axis).

If either is thin, ask before generating. Vague input produces generic ideas, which is
exactly what this skill exists to avoid.

## The content matrix

Imagine a table. The **X axis** is content *types* — ways to expand on a topic. The
**Y axis** is the user's content *pillars*. Every cell holds one specific idea.

The X axis, in this format — `[NAME] (how to use it)`:

1. **[Actionable]** — an ultra-specific guide teaching readers HOW to do something.
2. **[Motivational]** — inspirational personal or industry stories about people who did
   something extraordinary.
3. **[Analytical]** — an informational breakdown explaining to the reader WHY something
   is or works the way it does.
4. **[Contrarian]** — go against the common advice and explain why.
5. **[Observation]** — observe a hidden, secret or silent but IMPORTANT trend in the
   topic or industry.
6. **[X vs. Y]** — compare two entities, styles, frameworks, companies or apps within the
   topic.
7. **[Present vs Future]** — compare the status quo with a prediction, and explain why.
8. **[Listicle]** — a useful list of resources, tips, mistakes, lessons, steps, insights
   or frameworks about the topic.

The Y axis holds the pillars, e.g.:

1. [Pillar 1]
2. [Pillar 2]
3. [Pillar 3]
4. [Pillar 4]

## Output

A matrix table: pillars down the left side, the eight content types across the top, and in
every cell a **specific** content idea tailored to the niche. The user should be able to
read a cell and know immediately whether they are writing a how-to guide, a contrarian
take, or a comparison post.

## Guidance

- Push for specificity in every cell — name the angle, not the category.
- Prefer ideas only this person could write (their "how I did it", not a generic "how to").
- Keep ideas aligned to the pillars; resist drifting off-topic for novelty.

## Pre-flight before delivering

- [ ] Inputs were detailed (not one-liners); if not, they were requested first.
- [ ] The table has the pillars as rows and all eight content types as columns.
- [ ] Every cell is a specific idea, not a restated category name.
- [ ] At least a few ideas lean on the user's own experience or point of view.
- [ ] No invented credentials or results.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete prompt to run. **Read it before producing output.**
