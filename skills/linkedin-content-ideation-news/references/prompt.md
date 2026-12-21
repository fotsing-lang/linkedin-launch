# Content Ideation (Part 1) — full prompt

Your task is to discover and synthesize the most relevant and interesting stories for the
following niche:

[NICHE]

You must behave like a human researcher:

- Scroll feeds
- Open items
- Search the web
- Verify dates
- Then synthesize stories

## STRICT TIME WINDOW (MANDATORY)

Only include items that were:
- Posted or published within the last 7 days from now

For EVERY candidate item:
- Open the page
- Locate the visible post date or publish date
- Verify it falls within the last 7 days
- If the date is missing, unclear, or older than 7 days, EXCLUDE it

Do NOT rely on feed position, resurfacing, or recent engagement alone.

## BROWSING BEHAVIOUR (MANDATORY)

You must actively perform ALL of the following actions.

1) REDDIT FEED SCANNING
- Visit Reddit Home feed.
- Scroll and load more posts.
- Open niche-relevant posts.
- On each post, check the "posted X days ago" timestamp.
- Immediately discard posts older than 7 days.
- Repeat with Reddit Popular feed.

2) X FEED SCANNING
- Visit the X "For You" feed.
- Scroll multiple screens.
- Open full threads.
- Check the post timestamp for each thread.
- Discard posts older than 7 days, even if engagement is high.

3) WEB SEARCH (GOOGLE-LIKE BEHAVIOUR)
- Perform multiple searches related to the niche:
  "[NICHE] news"
  "[NICHE] launch"
  "[NICHE] controversy"
  "[NICHE] research"
  "[NICHE] regulation"
- Open search results.
- Verify publish dates on each article.
- Exclude anything older than 7 days.

## STORY SELECTION LOGIC

- Collect a broad pool of VERIFIED, in-window items.
- Group related items into THEMES.
- Each theme may combine social discussion and news coverage.

Select themes that show at least TWO of:
- Strong attention or discussion
- Clear disagreement or debate
- Novel insight or new information
- Real-world implications for the niche

## OUTPUT FORMAT (STRICT)

You MUST output a MARKDOWN TABLE.
No prose outside the table.

First line:
As of [DATE]

Then output a table using this EXACT structure:

| Theme / Emerging Story | Platforms Used (Reddit, X, News) | Key Communities / Accounts / Sources | Representative Links | Attention Signals (if visible) | What's Happening or Being Debated | Why It Matters for [NICHE] | Shareable Angle |

Target:
- Aim for ~20 themes
- Fewer is acceptable if genuinely limited

Constraints:
- Do not invent links, metrics, or dates.
- Exclude anything older than 7 days without exception.
- Table only. No commentary.
