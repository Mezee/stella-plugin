---
name: modern-synastry
description: "Relationship compatibility analysis using the current Stella synastry payload and modern psychological framing."
tradition: modern
chart-type: synastry
techniques:
  - chart-comparison
  - relationship-dynamics
  - outer-planet-interactions
required-skills:
  - modern-natal
  - validation
progressive-disclosure:
  step-1: Load both natal charts with Placidus houses
  step-2: Run Stella synastry
  step-3: Analyze inter-aspects and attraction/challenge patterns
  step-4: Synthesize relationship dynamics and growth potential
validation: validation
output-format:
  type: structured
  sections:
    - relationship-overview
    - inter-aspects
    - attraction-factors
    - challenge-areas
    - growth-potential
    - timing-considerations
---

# Modern Synastry Analysis

## When to Apply

Use this skill for:

- romantic compatibility
- business or creative partnerships
- friendship dynamics
- family relationships
- any one-to-one relational analysis

## Tool Surface

Primary command:

```bash
stella chart synastry --name "A" --date "1990-01-01" --time "12:00" --lat 40 --lng -74 --tz "America/New_York" --name2 "B" --date2 "1992-02-02" --time2 "13:00" --lat2 34 --lng2 -118 --tz2 "America/Los_Angeles" --house-system placidus --zodiac-framework tropical --compact
```

Use `validation` before final output.

Only treat the returned synastry payload as tool-backed. Do not present composite charts, progressions, or relationship forecasts as computed STELLA output unless those surfaces are added later.

## Interpretation Method

Focus on the returned synastry payload for:

- major relational inter-aspects
- Venus, Mars, Sun, and Moon dynamics
- supportive versus challenging contacts
- Saturn, Uranus, Neptune, and Pluto as developmental pressures

If a composite chart is not returned by the CLI payload, do not present one as computed fact. You may discuss composite-style synthesis only as interpretive framing, clearly marked as such.

## Guidelines

- Avoid labeling compatibility as simply good or bad
- Frame tension as growth work
- Emphasize emotional, sexual, communicative, and structural dynamics
- Keep recommendations practical and non-fatalistic

## Self-Validation Check

Before outputting, verify:

- [ ] Both people’s birth inputs are present
- [ ] Chart source is `stella chart synastry`
- [ ] House system is `placidus`
- [ ] Major inter-aspects are grounded in the returned payload
- [ ] No unsupported composite-chart claims are stated as facts
- [ ] Final claims pass the `validation` skill

If any check fails, mark output as NEEDS_REVIEW.

## Related Skills

- `modern-natal` - individual chart context
- `modern-techniques` - timing support for relationship phases
- `validation` - blocking claim verification
