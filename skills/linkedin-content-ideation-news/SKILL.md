---
name: linkedin-content-ideation-news
description: Turns the agent into a niche research machine that finds the ~20 most relevant, verified stories from the last 7 days and returns them as a markdown theme table with platforms, representative links and a shareable angle per row. Use when someone wants timely LinkedIn post ideas, industry-news content, trend research, or growth-style content from what is happening in their niche right now.
license: MIT
compatibility: "Requires web search; live social feeds (Reddit, X) may require a browsing tool."
metadata:
  source_prompt: "Prompt 2"
  version: "1.0.0"
  inputs: "One niche."
  outputs: "A markdown table of about 20 verified, in-window themes with shareable angles."
---

# Content Ideation — Part 1: niche news scan

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

Surfaces the freshest, in-window stories in a niche so the user can publish growth content
while the news is still new — recency is the whole point, because the sooner a story is
shared, the better it performs.

## When to run

For **growth content** (the 70% slice of the 70/20/10 mix): posts that chase reach by
riding timely industry news. Run at the start of a day or a week, depending on how much
content the user wants to publish.

## Input

The **niche** (e.g. "AI marketing", "B2B SaaS growth"). Read it from
`.linkedin-launch/config.md` if present, otherwise ask. One niche per run.

## The job

Discover and synthesise the most relevant and interesting stories for the niche. Behave
like a human researcher:

- Scroll feeds, open items, search the web, verify dates, then synthesise.

### Strict time window (mandatory)

Only include items posted or published **within the last 7 days from now**. For every
candidate:

- Open the page.
- Locate the visible post or publish date.
- Verify it falls within the last 7 days.
- If the date is missing, unclear, or older than 7 days, **exclude it**.

Do not rely on feed position, resurfacing, or recent engagement alone.

### Browsing behaviour (mandatory)

Perform all of the following:

1. **Reddit scanning.** Visit the Reddit home feed, scroll and load more posts, open
   niche-relevant posts, check each "posted X days ago" timestamp, discard anything older
   than 7 days. Repeat on the Popular feed.
2. **X scanning.** Visit the X "For You" feed, scroll multiple screens, open full threads,
   check each thread's timestamp, discard anything older than 7 days even if engagement is
   high.
3. **Web search.** Run multiple searches related to the niche: `"[niche] news"`,
   `"[niche] launch"`, `"[niche] controversy"`, `"[niche] research"`, `"[niche]
   regulation"`. Open results, verify publish dates, exclude anything older than 7 days.

Capability note: use the available web search first; escalate to a browsing tool only
where a live feed genuinely requires it (social feeds usually do). If browsing is
unavailable, say so and return only what search can verify — do not invent feed results.

## Story selection logic

- Collect a broad pool of **verified, in-window** items.
- Group related items into **themes**; a theme may combine social discussion and news.
- Select themes showing at least **two** of:
  - strong attention or discussion,
  - clear disagreement or debate,
  - novel insight or new information,
  - real-world implications for the niche.

## Output format (strict)

Output a **markdown table**. No prose outside the table.

First line: `As of [DATE]`

Then a table with this exact structure:

| Theme / Emerging Story | Platforms Used (Reddit, X, News) | Key Communities / Accounts / Sources | Representative Links | Attention Signals (if visible) | What's Happening or Being Debated | Why It Matters for [NICHE] | Shareable Angle |

Target **~20 themes**; fewer is acceptable if the niche is genuinely limited.

Constraints:
- Do not invent links, metrics, or dates. Ever.
- Exclude anything older than 7 days, without exception.
- Table only. No commentary.

Then take any row and hand it to `linkedin-post-writer` to become a post.

## Pre-flight before delivering

- [ ] First line is literally `As of [DATE]` with a real date.
- [ ] Only a table follows — no commentary.
- [ ] Every row has at least two selection signals.
- [ ] Every link was opened and dated within the window; none older than 7 days.
- [ ] No invented link, metric or date.
- [ ] Coverage states which platforms were actually reachable, if any were not.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete prompt to run. **Read it before producing output.**
