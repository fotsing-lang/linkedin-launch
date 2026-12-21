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

<!-- skills:begin -->
| Skill | What it does | From |
|---|---|---|
| [`linkedin-analytics-dashboard`](skills/linkedin-analytics-dashboard/SKILL.md) | Audits a LinkedIn analytics export — discovery, engagement, top posts, followers and demographics — and builds a dark-themed interactive dashboard plus a written growth analysis with five specific content recommendations. | Prompt 9 |
| [`linkedin-carousels`](skills/linkedin-carousels/SKILL.md) | Turns a topic or article into a LinkedIn carousel at 4:5 (1080x1350) — first a slide-by-slide design brief for approval, then a generated carousel in a consistent brand style. | Prompt 7 |
| [`linkedin-content-ideation-matrix`](skills/linkedin-content-ideation-matrix/SKILL.md) | Generates dozens of evergreen LinkedIn content ideas by mapping the user's content pillars (Y axis) against eight content types (X axis) — actionable, motivational, analytical, contrarian, observation, X vs Y, present vs future and listicle — into a matrix table with one specific idea per cell. | Prompt 3 |
| [`linkedin-content-ideation-news`](skills/linkedin-content-ideation-news/SKILL.md) | Turns the agent into a niche research machine that finds the ~20 most relevant, verified stories from the last 7 days and returns them as a markdown theme table with platforms, representative links and a shareable angle per row. | Prompt 2 |
| [`linkedin-hooks`](skills/linkedin-hooks/SKILL.md) | Writes scroll-stopping LinkedIn hook variations — a distinct opening line (40 characters, no question) followed by a contrasting bold opinion — using digits, first-person phrasing and tension. | Prompt 4 |
| [`linkedin-infographics`](skills/linkedin-infographics/SKILL.md) | Creates a hand-drawn, whiteboard-style infographic at 1080x1350 for LinkedIn — first a content brief with visual suggestions, then a single generated image in coloured marker and highlighter style. | Prompt 6 |
| [`linkedin-launch`](skills/linkedin-launch/SKILL.md) | Orchestrator for building and monetizing a LinkedIn presence with AI. | Orchestrator |
| [`linkedin-post-writer`](skills/linkedin-post-writer/SKILL.md) | Drafts a ready-to-publish, mobile-skimmable LinkedIn post — 20 lines or fewer, ~200-250 words, a blank line after every line, a bolded hook, a contrasting twist, a core built on a chosen framework (PAS, AIDA, BAB, STAR or SLAY) and a repost call to action. | Prompt 5 |
| [`linkedin-profile-optimizer`](skills/linkedin-profile-optimizer/SKILL.md) | Rebuilds a LinkedIn profile into a conversion tool — headline options, a mobile-formatted About section, storytelling Experience rewrites, a Featured section strategy, and four ready-to-use image prompts (banner, profile picture, two Featured tiles) in exact LinkedIn pixel sizes. | Prompt 1 |
| [`linkedin-quote-posts`](skills/linkedin-quote-posts/SKILL.md) | Suggests viral-style motivational quote options grouped by category from a caption, then provides a 1080x1350 image prompt to bake the chosen quote into a reference style. | Prompt 8 |
<!-- skills:end -->

Supporting docs live in [`docs/`](docs): the [content strategy](docs/content-strategy.md)
(the 70/20/10 mix and the operating principles), the [copy frameworks](docs/copy-frameworks.md),
and the [visual specs](docs/visual-specs.md) (exact image dimensions).

The table above, the full [skills report](SKILLS.md) and the machine-readable [registry](index.json)
are **generated** from the skills by `scripts/generate_catalog.py` — edit a skill, not the
catalogue. Each skill also ships `evals/evals.json`; the evaluation status is tracked in
[BENCHMARK.md](BENCHMARK.md).

---

## Quality gates

Every skill is held to the [Agent Skills specification](https://agentskills.io/specification)
and this repository's own rules. Two scripts run in CI on every push and pull request:

- `python3 scripts/generate_catalog.py --check` — fails if `index.json`, `SKILLS.md` or the
  README table has drifted from the skills.
- `python3 scripts/validate_skills.py` — checks frontmatter and naming, description length,
  `metadata.version`, body size, one-level-deep `references/`, resolution of every bundled
  path, relative links, and the `evals/` schema.

A scheduled job additionally checks external links with
[lychee](https://github.com/lycheeverse/lychee). Whether each skill beats a no-skill baseline
is tracked in [BENCHMARK.md](BENCHMARK.md).

Run the same checks locally:

```bash
pip install -r requirements.txt
python3 scripts/generate_catalog.py --check
python3 scripts/validate_skills.py
```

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
