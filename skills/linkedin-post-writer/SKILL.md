---
name: linkedin-post-writer
description: Drafts a ready-to-publish, mobile-skimmable LinkedIn post — 20 lines or fewer, ~200-250 words, a blank line after every line, a bolded hook, a contrasting twist, a core built on a chosen framework (PAS, AIDA, BAB, STAR or SLAY) and a repost call to action. Use when someone wants a LinkedIn post written or rewritten from a topic and context, or wants a post in a specific copywriting framework.
license: MIT
metadata:
  source_prompt: "Prompt 5"
  version: "1.0.0"
  inputs: "Topic, framework (PAS, AIDA, BAB, STAR or SLAY) and post context."
  outputs: "A ready-to-publish post, <=20 lines, framework-structured, ending with a repost call to action."
---

# Skimmable LinkedIn Posts

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

Writes a post that is short, easy to skim on a phone, and built on a framework the reader
recognises without knowing its name.

## Inputs to collect first

Ask three questions, then write:

1. **Topic** — the single subject of the post.
2. **Framework** — pick one of **PAS, AIDA, BAB, STAR, or SLAY**.
3. **Post context** — who should read this and why it matters; any facts, stats, or tone
   notes.

For the topic, run `linkedin-content-ideation-news` (timely) or
`linkedin-content-ideation-matrix` (evergreen) first if there is not one yet.

## Global rules for the post

- Maximum **20 lines**, about **200-250 words** (~1,200 characters).
- **Blank line after every line.**
- Most lines: **one sentence, 55 characters or fewer**.
- Up to 4 lines may be mini-paragraphs (2-3 sentences, 110 characters or fewer).
- **Grade-6 words.** Zero adverbs, zero jargon, zero fluff.
- **No em dashes.**
- **No questions** unless the hook itself is a question.
- No emojis except: checkmarks for numbered lists (1. 2. 3.) and the recycle symbol in the
  CTA.
- **Rule of Three:** at most two trios per post.
- Vary sentence starts; avoid over-using "I".

## Post structure

- **Line 1 — Hook.** Bold the chosen hook, 50 characters or fewer.
- **Line 2 — Twist / Contrast.** Opposes or surprises the hook, 50 characters or fewer.
- **Lines 3-18 — Core, via the chosen framework.** Split the framework stages into 3-5
  lines each. Lists inside any stage must have exactly three items (1. 2. 3.). Use arrows
  to show flow where helpful.
- **Lines 19-20 — Wrap & CTA.** Two or three lines that lock the lesson. Finish with one of
  these phrases followed by the recycle symbol: "Repost if", "Repost this", or "If this
  helped, repost".

Framework maps:

- **PAS**: Problem → Agitation → Solution
- **AIDA**: Attention → Interest → Desire → Action
- **BAB**: Before → After → Bridge
- **STAR**: Situation → Task → Action → Result
- **SLAY**: Story → Lesson → Actionable advice → You

See `docs/copy-frameworks.md` for a worked example of each.

## Deliverable

Return the **finished post only**. No extra notes.

## Pre-flight before delivering

- [ ] ≤ 20 lines and roughly 200-250 words.
- [ ] A blank line after every line.
- [ ] Most lines ≤ 55 characters; no more than 4 mini-paragraphs.
- [ ] Line 1 is a bolded hook ≤ 50 characters; line 2 contradicts it and is ≤ 50.
- [ ] The core follows the chosen framework's stages.
- [ ] No em dashes, no adverbs/jargon, no questions (unless the hook is one).
- [ ] Emojis limited to numbered-list checkmarks and the CTA recycle symbol.
- [ ] Ends with one of the three repost CTAs plus the recycle symbol.
- [ ] Returned the post only — no commentary.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete prompt to run. **Read it before producing output.**
