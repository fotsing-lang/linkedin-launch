---
name: linkedin-quote-posts
description: Suggests viral-style motivational quote options grouped by category from a caption, then provides a 1080x1350 image prompt to bake the chosen quote into a reference style. Use when someone wants a quote graphic, quote post, text-on-image visual, or a fast, low-lift visual post for LinkedIn.
license: MIT
compatibility: "Requires an image-generation tool and a reference image for the style."
metadata:
  source_prompt: "Prompt 8"
  version: "1.0.0"
  inputs: "A caption, plus a reference image for the quote graphic's style."
  outputs: "Quote options grouped by category, then a 1080x1350 quote image."
---

# Quote Posts

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

The lowest-lift way to make a visual post: a quote. Two prompts work together here — text
options first, then the image.

## When to run

When the user wants a quick visual with little effort, or a motivational post built around
a line.

## Process

**Step 1 — quotes.** Give the model the user's **caption**. It returns a set of **quote
options grouped by category**. For an inspirational post, pick from the inspirational
category.

**Step 2 — the visual.** Take the chosen quote to an **image tool with a reference image**.
The tool recreates that reference's style with the chosen quote baked in.

**Size.** Generate at **1080 x 1350 pixels** — the optimal LinkedIn feed size. It takes
maximum space; anything horizontal gets lost in the feed.

## Pre-flight before delivering

- [ ] Quote options are grouped by category and clearly labelled.
- [ ] The chosen quote fits the caption's meaning.
- [ ] The image is specified at 1080 × 1350 (not horizontal).
- [ ] The reference image is cited so the style is reproducible.
- [ ] No invented attribution — if a quote is attributed, the attribution is real.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the quote-selection prompt. **Read it before producing options.**
- `docs/visual-specs.md` — LinkedIn image dimensions for reference.
