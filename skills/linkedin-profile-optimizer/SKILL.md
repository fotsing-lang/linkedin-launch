---
name: linkedin-profile-optimizer
description: Rebuilds a LinkedIn profile into a conversion tool — headline options, a mobile-formatted About section, storytelling Experience rewrites, a Featured section strategy, and four ready-to-use image prompts (banner, profile picture, two Featured tiles) in exact LinkedIn pixel sizes. Use when someone wants to optimize, rewrite or launch their LinkedIn profile, turn it into a landing page, or attract inbound leads and booked calls.
license: MIT
compatibility: "Requires an image-generation tool for the four visual assets; the banner and profile-picture prompts expect the user to attach a headshot photo."
metadata:
  source_prompt: "Prompt 1"
  version: "1.0.0"
  inputs: "Current profile, goal, audience, offer, up to two featured links, brand colours and social proof."
  outputs: "Three headline options, a mobile-formatted About, two storytelling Experience rewrites, a Featured strategy, and four separate image prompts."
---

# LinkedIn Profile Optimizer

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

A LinkedIn profile is a **landing page**, not a CV. Most people treat it like a CV, which
is why it converts nothing. This skill turns the profile into a conversion tool aimed at
one specific outcome: booked calls, inbound leads, newsletter subscribers, a job, or
partnerships.

## Inputs to collect first

Read `.linkedin-launch/config.md` if it exists. Otherwise ask for, and wait on, these
seven inputs:

1. The current profile (PDF download, screenshot, or pasted headline + About + experience).
2. The primary goal of the LinkedIn presence.
3. The target audience — specific, not "everyone".
4. The main offer or service.
5. Up to two external Featured links (URL + what each is).
6. Existing brand colours (hex), or accept suggested ones.
7. Social proof to highlight (years, clients, media, certifications, results).

**Stop and wait for the answers before generating anything.** If a value is missing, ask;
never invent a metric, client or result.

## The five outputs

Deliver these, in order:

1. **Headline — three options.**
2. **About section — copy-ready, mobile-formatted.**
3. **Experience — the top two roles rewritten as stories.**
4. **Featured section strategy — two items, both external.**
5. **Visual design brief — four separate, self-contained image prompts** (banner,
   profile picture, Featured tile 1, Featured tile 2).

## Step 1 — Headline

Write three options. Constraints:

- Maximum **50 characters** total (count them; verify before delivering).
- **Sentence casing only** — not Title Case.
- Lead with the core value immediately.
- Include the audience where the character budget allows.
- **No job titles** (no "Founder", "CEO", "Designer").
- No fluff, no filler. The headline must work standalone.

Format where it fits: `[Core value] + [for target audience]`.

- Option 1 — **Direct**: outcome + audience
- Option 2 — **Pain-focused**: problem + audience
- Option 3 — **Differentiator**: unique angle + audience

Right: "High-converting profiles for career switchers", "I help B2B founders book more
demos".
Wrong: "High-Converting Profiles For Career Switchers" (Title Case),
"Founder | CEO | Brand Strategist" (job titles), "Helping professionals build amazing
brands" (no specific audience).

## Step 2 — About section

Copy-ready, mobile-first formatting:

- Max **50-60 characters per line**.
- Hard line break after every sentence or phrase.
- No block paragraphs.
- Structure: **Hook → Struggle/Empathy → Method/Philosophy → Authority → CTA.**
- Tone: punchy, direct, human. Not corporate.
- The PAS frame (Problem → Agitate → Solution) works well here: take the reader through
  their frustration so it feels written for them.

## Step 3 — Experience section

Rewrite the top two roles. Same mobile flow as About:

- Max 50-60 characters per line, hard line break after each sentence/phrase.
- No bullet lists of duties.
- Storytelling format: **Context → Challenge → Action → Result.**
- Open with a hook about what they did, not their job title.
- Tell the story of the impact; end with a concrete result or a learning.
- Tone: narrative, human, reads like a post, not a résumé.
- Length: **8-12 lines per role maximum.**

Right:

```
I walked into a team that had lost 3 managers in 2 years.
Morale was gone. Revenue was slipping.
I didn't start with strategy decks. I started with listening.
Within 6 months we rebuilt the culture.
Within 12 months revenue was up 40%.
That taught me everything about leading through chaos.
```

Wrong: "Managed a team of 15 sales representatives / Responsible for Q3 revenue targets /
Implemented new CRM system".

## Step 4 — Featured section strategy

The Featured section drives action. **Every item must link externally.**

- Maximum **2 items**.
- Both must be external links (landing page, booking form, newsletter signup, portfolio,
  case study).
- **No "DM me" items. No internal LinkedIn posts.**
- Titles **3-5 words**, benefit-focused. No subtitles.

- **Item 1 — primary conversion goal.** A direct path to the main offer (booking page,
  application form, sales page, discovery-call link).
- **Item 2 — secondary value / trust builder.** For people not ready to buy (newsletter,
  free resource, portfolio, case study, lead-magnet landing page).

## Step 5 — Visual design brief

Output **four separate image-generation prompts**, one per asset. Each must be fully
self-contained so it works pasted into an image tool as a standalone request. Do not
combine them, and do not describe them as a spec list — write each as a direct instruction.

Exact LinkedIn dimensions:

| Asset | Size (px) |
|---|---|
| Banner | **1584 × 396** |
| Profile picture | **400 × 400** |
| Featured tile 1 | **552 × 368** |
| Featured tile 2 | **552 × 368** |

For **banner** and **profile picture**, the user attaches their headshot alongside the
prompt; write the prompt to say so ("Using the attached photo of me…"). For **tiles**, no
photo is needed. State the brand hex colours, and make tile 2 visually distinct from tile 1
(swap primary/secondary usage) while staying consistent.

End the conversation **at the design brief**. Do not offer a launch post, an engagement
strategy, or any extra content.

## Pre-flight before delivering

- [ ] Each headline is ≤ 50 characters, sentence case, and free of job titles.
- [ ] The About and Experience lines respect the 50-60 character mobile limit.
- [ ] The Experience rewrites are story-shaped (context → challenge → action → result),
      8-12 lines per role.
- [ ] Featured items are exactly two, both external links, titles 3-5 words.
- [ ] Four **separate** image prompts are present, at the exact pixel sizes above.
- [ ] No invented metric, client or result — every number traces to the user's input.
- [ ] Output stops at the design brief.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete, verbatim prompt to run (also usable by anyone
  pasting it into a chat tool). **Read it before producing output; follow its steps.**
