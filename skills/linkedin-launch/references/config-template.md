# Brand config template

The skills read `.linkedin-launch/config.md` in the user's working directory. This is the
shape to write when it does not exist. It holds *specifics only* — the process lives in
the skills.

```markdown
# LinkedIn Launch — brand config

## Goal
<Primary goal: Booked calls | Inbound leads | Newsletter subscribers | Job opportunities | Partnerships>

## Audience
<One specific group. e.g. "B2B SaaS founders", "career switchers over 40", NOT "everyone".>

## Offer
<Main offer/service: e.g. coaching, consulting, freelance web design, agency growth>

## Featured links
- Link 1: <URL> — <what it is: booking page | sales page | landing page>
- Link 2: <URL> — <what it is: newsletter | lead magnet | case study | portfolio>

## Brand colours
- Primary: <hex, e.g. #1E3A5F>
- Secondary: <hex, e.g. #4ECDC4>
- (If none given, suggest two that fit the positioning.)

## Social proof
<Years of experience, client count, media features, certifications, best results.>

## Content pillars
- <Pillar 1, e.g. AI content creation>
- <Pillar 2, e.g. LinkedIn growth>
- <Pillar 3, e.g. personal branding>
- <Pillar 4, e.g. marketing automation>

## Notes
<Tone, constraints, anything the skills should respect.>
```

## Rules for the config

- Private and git-ignored. Never commit it, never publish its contents.
- If a value is missing, ask for it — do not invent one. A fabricated metric in a profile
  or post is a serious error.
- Keep it current: stale numbers (from six months ago) produce stale output in every
  skill.
