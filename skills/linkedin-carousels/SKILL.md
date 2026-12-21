---
name: linkedin-carousels
description: Turns a topic or article into a LinkedIn carousel at 4:5 (1080x1350) — first a slide-by-slide design brief for approval, then a generated carousel in a consistent brand style. Use when someone wants a carousel, document post, slide deck, swipe post or a multi-slide visual to teach or tell a story on LinkedIn.
license: MIT
compatibility: "Requires an image-generation tool that renders consistent text across slides."
metadata:
  source_prompt: "Prompt 7"
  version: "1.0.0"
  inputs: "Carousel content and a brand style (palette and typography)."
  outputs: "An approved slide-by-slide brief, then a 1080x1350 (4:5) carousel."
---

# Carousels

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

The same two-step approach as infographics, applied to a multi-slide carousel: brief first,
approve the outline, then generate each slide.

## When to run

When the content needs **several slides to develop** — a narrative, a step-by-step, a
comparison. For a single teaching graphic, use `linkedin-infographics`; for one quote, use
`linkedin-quote-posts`.

## Input

The content for the carousel, plus the **brand style**. Read the brand colours from
`.linkedin-launch/config.md`. Edit the brand style to match the user's own before running —
the colours and typography in `references/prompt.md` are only an example.

## Process

**Step 1 — the content strategy.** Analyse the input and produce a **design brief with
visual suggestions**: the slide-by-slide breakdown. **Do not generate images yet.** Stop and
ask for approval on the outline.

**Step 2 — the visual generation.** Once approved, generate the images **one by one** (or
the whole carousel in one shot, if that is what the user prefers).

Format: **vertical, 4:5 aspect ratio (1080 x 1350)**.

If the user wants to fine-tune, use follow-up prompts or copy the brief into a document and
edit it directly.

## Pre-flight before delivering

- [ ] A slide-by-slide brief with visual suggestions was produced and approved first.
- [ ] The carousel is generated at 1080 × 1350 (4:5).
- [ ] The style is consistent across slides and matches the chosen brand style.
- [ ] Slide one works as a visual hook — the cover is one of the two things that decides
      whether the carousel performs.
- [ ] Every claim and number is true and traces to the input.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete carousel prompt. **Read it before starting step 1.**
- `docs/visual-specs.md` — LinkedIn image dimensions for reference.
