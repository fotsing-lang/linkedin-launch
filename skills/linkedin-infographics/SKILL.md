---
name: linkedin-infographics
description: Creates a hand-drawn, whiteboard-style infographic at 1080x1350 for LinkedIn — first a content brief with visual suggestions, then a single generated image in coloured marker and highlighter style. Use when someone wants an infographic, whiteboard graphic, cheat sheet, educational visual or a high-reach graphic for a LinkedIn post.
license: MIT
compatibility: "Requires an image-generation tool that renders text in a hand-drawn style."
metadata:
  source_prompt: "Prompt 6"
  version: "1.0.0"
  inputs: "Source material (a post, blog, research or newsletter) to turn into a graphic."
  outputs: "An approved infographic brief, then a single 1080x1350 whiteboard-style image."
---

# Infographics (whiteboard style)

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

The hand-drawn whiteboard style stops the scroll because it reads as educational and
authentic. This skill produces it in two steps so the layout is approved before any image
is generated.

## When to run

When a post's job is to **teach** — a short list, a cheat sheet, a process — and a visual
will carry more reach than the text. For a multi-slide narrative, use
`linkedin-carousels` instead; for a single quote, use `linkedin-quote-posts`.

## Input

Whatever is to become the infographic: a post, a blog, research, a newsletter, a framework.
Bring the point of view — a generic list makes a generic infographic.

## Process

**Step 1 — brief.** Turn the input into an **infographic brief**: the layout, the sections
in order, and **visual suggestions** for each. The visual-suggestion part is what makes the
result look good in the feed. Review and edit the brief with the user, then approve it.

**Step 2 — master prompt.** Once approved, paste the master prompt
(`references/prompt.md`) with the content and layout inserted. Generate a **single image**
at **1080 x 1350**.

## Style essentials

- Looks like a **photograph of a real whiteboard or large paper notepad**.
- Created with **coloured marker pens** (black, blue, red, green) and **highlighters**
  (yellow/orange). Lines slightly imperfect, wobbly, ink-on-surface.
- **No digital fonts** — every heading and bullet is handwritten marker text.
- Multi-colour markers for emphasis; large, legible text.
- The footer line, handwritten in the same style: `Follow [YOUR NAME] — [YOUR POSITIONING]
  for more helpful content | Repost ♻` (replace the placeholders with the user's own name
  and positioning).

## Pre-flight before delivering

- [ ] A brief with explicit visual suggestions was produced and approved before generation.
- [ ] The image is framed at 1080 × 1350.
- [ ] The style is hand-drawn marker/highlighter — no clean digital type.
- [ ] The footer line is present and templated to the user's name/positioning.
- [ ] Every claim and number in the graphic is true and traces to the input.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the master image prompt. **Read it before generating the image.**
- `docs/visual-specs.md` — LinkedIn image dimensions for reference.
