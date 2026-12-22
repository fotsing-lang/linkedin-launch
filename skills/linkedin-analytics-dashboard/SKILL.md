---
name: linkedin-analytics-dashboard
description: Audits a LinkedIn analytics export — discovery, engagement, top posts, followers and demographics — and builds a dark-themed interactive dashboard plus a written growth analysis with five specific content recommendations. Use when someone wants to analyze their LinkedIn performance, find their best posts, measure follower growth, or plan an optimal posting schedule from their own data.
license: MIT
compatibility: "Requires reading an XLSX/CSV export and running code to render a charting dashboard."
metadata:
  source_prompt: "Prompt 9"
  version: "1.1.0"
  inputs: "A LinkedIn analytics export (discovery, engagement, top posts, followers, demographics)."
  outputs: "A dark-themed interactive dashboard plus a written growth analysis and five content recommendations."
---

# LinkedIn Analytics Dashboard

> Part of **LinkedIn Launch** — open-source (MIT). Methodology adapted from Charlie Hills'
> "9 prompts behind the 200k LinkedIn system" (see the repository's `ATTRIBUTION.md`).
> Feedback: open an issue in this repository.

## Stop condition — read before anything else

Produce nothing that requires data you do not have.

- **No export file** → the deliverable is a request for it: say how to get it (LinkedIn analytics
  page → set the date range → **Export**, top right), and stop. Do not produce a dashboard,
  audience panels, or an "illustrative" stand-in.
- **Figures the user typed in chat** (e.g. "120,000 impressions, 4,800 engagements") may be used
  for arithmetic on them alone — an engagement rate, a per-day average — and each such figure
  must be labelled as computed from the supplied summary, **not** from the export.
- **Panels that need the export** (job titles, industries, seniority, company size, top locations,
  top posts) are named as *missing* when the file is absent. They are never estimated and never
  filled with plausible values.

A dashboard built on invented figures is worse than no dashboard: it reads as evidence.

Creating content without analyzing it is a waste of time. The top 20% of posts drive the
majority of results — this skill finds them and turns them into a plan.

## Input

The user's **LinkedIn analytics export**. To get it: open the LinkedIn analytics page, set
the date range, and click **export** in the top right. Upload that file (XLSX/CSV).

Do not run this without real data. If the user has not been posting for at least ~2-4
weeks, say so — the trendlines need a baseline to mean anything.

## What the export contains

- **DISCOVERY** — overall impressions and reach
- **ENGAGEMENT** — daily impressions and engagements over time
- **TOP POSTS** — top 50 posts by engagements and by impressions
- **FOLLOWERS** — daily new followers plus total count
- **DEMOGRAPHICS** — job titles, locations, industries, seniority, company size, top
  companies

## Process

**Step 1 — data extraction.** Read **every sheet**. Parse all data; clean messy headers;
**merge** the two TOP POSTS tables (by engagements and by impressions) into one unified
dataset per post.

**Step 2 — the dashboard.** Build a single interactive dashboard visualising the data.
Capability note: produce a self-contained interactive chart artifact (e.g. a single
HTML/React page using a charting library such as Recharts) adapted to the environment; the
panels below are the requirement, the technology is not. Panels:

1. **Headline metrics** — total impressions, total reach, new followers, avg daily
   impressions, avg daily engagements, avg engagement rate (engagements/impressions),
   total posts tracked.
2. **Engagement trend** — daily impressions and engagements over the full range, two
   y-axes, with the top 3 spike days marked.
3. **Follower growth** — daily new followers over time, a 7-day moving average, and
   cumulative gain.
4. **Post performance scatter** — impressions (x) vs engagements (y), colour-coded into
   four quadrants: high reach + high engagement (stars), high reach + low engagement (viral
   but shallow), low reach + high engagement (niche gold), low reach + low engagement
   (underperformers). Dots clickable/hoverable to show post URL and date.
5. **Day-of-week heatmap** — average impressions and engagement by weekday.
6. **Audience breakdown** — job titles, industries, seniority, company size, top
   locations.

Use a **dark background (#0f1117)** with accent colours, responsive layout, and human
number formatting (67K, not 67000). Show the total follower count prominently.

**Step 3 — the written analysis.** After the dashboard, deliver a written analysis with
these sections: Performance Summary, Top Post Patterns, Audience-Content Fit, Growth
Velocity, Day and Timing Strategy, and **5 Specific Content Recommendations**. Use numbers.
No fluff.

Full section-by-section requirements are in `references/prompt.md`.

## Pre-flight before delivering

- [ ] The **Stop condition** was honoured: every figure traces to the export or to numbers the
      user supplied, and no audience/demographic panel was fabricated without the file.
- [ ] Every sheet in the export was read (not just the first).
- [ ] The two TOP POSTS tables were merged, not used separately.
- [ ] The dashboard shows all six panels and formats large numbers (e.g. 67K).
- [ ] The analysis uses the export's actual numbers, never invented ones.
- [ ] Growth velocity projects 30/60/90 days from the measured pace.
- [ ] Exactly five content recommendations, each with an angle, the data behind it, the
      audience segment, and the expected impact.
- [ ] Follower total is shown prominently.

Fix any unchecked box before delivering.

## Reference files

- `references/prompt.md` — the complete prompt to run. **Read it before starting.**
