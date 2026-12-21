# LinkedIn Launch

**A portable set of AI skills for building, optimizing and monetizing a LinkedIn presence.**

LinkedIn Launch turns a proven, AI-driven LinkedIn system into ten installable skills.
Each skill is a self-contained folder with a `SKILL.md` (the standard skill format,
understood by Claude, Codex, OpenCode and other agent harnesses) plus a `references/`
folder holding the exact prompt to run.

The methodology is adapted from **Charlie Hills' "9 prompts behind the 200k LinkedIn
system"** — the system he used to grow past 200,000 followers and turn LinkedIn into a
lead pipeline. It is an *outcome* system, not a hacks list: build a profile that
converts, publish a mix of content every day, and let the data tell you what to double
down on. See [ATTRIBUTION.md](ATTRIBUTION.md) for provenance and credit.

---

## What's inside

| Skill | What it does | From |
|---|---|---|
| [`linkedin-launch`](skills/linkedin-launch/SKILL.md) | **Orchestrator.** Routes your request to the right skill and sequences the whole end-to-end workflow. Start here if you don't know where to start. | — |
| [`linkedin-profile-optimizer`](skills/linkedin-profile-optimizer/SKILL.md) | Rebuilds your profile into a conversion tool: headline, About, Experience, Featured strategy, plus four ready-to-use image prompts (banner, profile picture, two Featured tiles) in exact LinkedIn pixel sizes. | Prompt 1 |
| [`linkedin-content-ideation-news`](skills/linkedin-content-ideation-news/SKILL.md) | Scans your niche for the ~20 most relevant, verified stories from the last 7 days and returns a theme table with shareable angles. | Prompt 2 |
| [`linkedin-content-ideation-matrix`](skills/linkedin-content-ideation-matrix/SKILL.md) | Maps your content pillars against eight content types to generate dozens of evergreen ideas from your own expertise. | Prompt 3 |
| [`linkedin-hooks`](skills/linkedin-hooks/SKILL.md) | Writes scroll-stopping first lines: an unexpected opener plus a contradictory line, 40 characters each, with digits and first-person phrasing. | Prompt 4 |
| [`linkedin-post-writer`](skills/linkedin-post-writer/SKILL.md) | Drafts a ready-to-publish, mobile-skimmable LinkedIn post in a chosen framework (PAS, AIDA, BAB, STAR, SLAY). | Prompt 5 |
| [`linkedin-infographics`](skills/linkedin-infographics/SKILL.md) | Creates a hand-drawn whiteboard-style infographic at 1080×1350 — brief first, then the image. | Prompt 6 |
| [`linkedin-carousels`](skills/linkedin-carousels/SKILL.md) | Turns a topic or article into a 4:5 (1080×1350) carousel — slide-by-slide brief first, then generation. | Prompt 7 |
| [`linkedin-quote-posts`](skills/linkedin-quote-posts/SKILL.md) | Suggests quote options for a caption and a 1080×1350 image prompt to bake the chosen quote into a reference style. | Prompt 8 |
| [`linkedin-analytics-dashboard`](skills/linkedin-analytics-dashboard/SKILL.md) | Audits your LinkedIn analytics export and builds a dark-themed interactive dashboard plus a written growth analysis and five recommendations. | Prompt 9 |

Supporting docs live in [`docs/`](docs): the [content strategy](docs/content-strategy.md)
(the 70/20/10 mix and the operating principles), the [copy frameworks](docs/copy-frameworks.md),
and the [visual specs](docs/visual-specs.md) (exact image dimensions).

---

## Install

A skill is just a folder. Install by copying the folder into the directory your agent
discovers skills from.

**Claude Code** (confirmed path):

```bash
git clone https://github.com/<YOUR-GITHUB-USERNAME>/linkedin-launch.git
mkdir -p ~/.claude/skills
cp -R linkedin-launch/skills/* ~/.claude/skills/
```

Each skill is now available by name. Ask, for example, *"use linkedin-profile-optimizer
on my profile"*.

**Other harnesses (Codex, OpenCode, CLIs).** Most modern agent tools read the same
`SKILL.md` format (YAML frontmatter with `name` and `description`, then a Markdown body).
Point your tool at the `skills/` folder, or copy each `skills/<name>/` folder into its
skills directory. If your tool has no skills discovery, read
[AGENTS.md](AGENTS.md) for the single-instructions-file route, or paste the prompt from
`skills/<name>/references/prompt.md` straight into your assistant.

**Claude Code plugin marketplace.** The repo ships a `.claude-plugin/` manifest, so from
the repo root you can also register it as a local marketplace and install the plugin — see
[`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json).

---

## Quick start

1. **Set up your brand config (once).** Run the orchestrator; it asks seven intake
   questions (goal, audience, offer, featured links, brand colours, social proof) and
   offers to save them to `.linkedin-launch/config.md`. Every other skill reads that file,
   so you answer the questions once.
2. **Fix the profile first.** A profile is a landing page, not a CV. Run
   `linkedin-profile-optimizer`, then generate your banner, profile picture and two
   Featured tiles from its image prompts.
3. **Then publish.** Use `linkedin-content-ideation-news` for weekly, timely ideas and
   `linkedin-content-ideation-matrix` for evergreen ideas. Write with
   `linkedin-hooks` + `linkedin-post-writer`. Add visuals with `linkedin-infographics`,
   `linkedin-carousels` or `linkedin-quote-posts`.
4. **Then read the data.** Run `linkedin-analytics-dashboard` on your export and let the
   top 20% of posts decide what you make more of.

---

## The system at a glance

- **Post daily.** Manage quality over quantity, but post enough to get data — you don't
  know what works until you try.
- **Mix your content 70 / 20 / 10:** 70% growth content (news and broad reach), 20%
  authority content (your own frameworks and process), 10% conversion content (offers,
  told as a story).
- **You are the content.** *"How I did it"* beats *"how to do it."* If a stranger could
  have written it, delete it and rewrite it.
- **AI chops, you cook.** Use AI for prep and drafting, never to fake a voice. Everything
  ships only after you agree with it.

Full detail in [docs/content-strategy.md](docs/content-strategy.md).

---

## Repo layout

```
linkedin-launch/
├── README.md
├── ATTRIBUTION.md          # provenance and credit
├── LICENSE                 # MIT
├── CONTRIBUTING.md
├── AGENTS.md               # single-file instructions route for other agents
├── .claude-plugin/         # Claude Code plugin/marketplace manifest
├── skills/
│   ├── linkedin-launch/              # orchestrator
│   │   ├── SKILL.md
│   │   └── references/               # config template, routing detail
│   └── <nine more skills>/
│       ├── SKILL.md
│       └── references/prompt.md      # the exact prompt
└── docs/                   # human-facing playbook
```

## Contributing

Improvements, new prompt variants and fixes are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence and attribution

Released under the [MIT Licence](LICENSE). The LinkedIn methodology and prompt architecture
originate with **Charlie Hills**; this repo is an independent, restructured, portable
adaptation. Full credit in [ATTRIBUTION.md](ATTRIBUTION.md).
