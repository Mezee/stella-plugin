---
name: modern-techniques
description: "Modern timing and development workflows grounded in the Stella CLI commands that currently exist."
tradition: modern
techniques:
  - transits
  - solar-returns
  - lunar-returns
  - modern-planets
  - chiron-analysis
progressive-disclosure:
  step-1: Load natal chart with Placidus houses
  step-2: Analyze current transits
  step-3: Use solar or lunar return charts when relevant
  step-4: Interpret outer planets as developmental forces
  step-5: Synthesize psychological and timing themes
validation: validation
output-format:
  type: structured
  sections:
    - natal-baseline
    - transit-analysis
    - return-chart-analysis
    - modern-planet-themes
    - psychological-synthesis
---

# Modern Techniques

## When to Apply

Use this skill when the querent asks about:

- current astrological weather
- timing of transitions
- yearly themes
- monthly emotional cycles
- developmental and psychological growth periods

## Tool Surface

Use only CLI commands that currently exist:

```bash
stella timing transits --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --transit-date 2026-03-26 --house-system placidus --zodiac-framework tropical --compact
stella chart solar-return --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --year 2026 --house-system placidus --zodiac-framework tropical --compact
stella chart lunar-return --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --target-date 2026-03-26 --house-system placidus --zodiac-framework tropical --compact
```

Do not instruct agents to call nonexistent Stella CLI tools for secondary progressions or profections.

Only treat transits, solar returns, and lunar returns returned by the current CLI as tool-backed timing outputs.

## Interpretation Priorities

### Transits

- outer planet transits for deep change
- Saturn and Jupiter cycles for structure and growth
- major aspects with clear timing windows

### Solar Returns

- yearly emphasis
- return Ascendant and angular houses
- return chart house concentration

### Lunar Returns

- short-range emotional and situational emphasis
- monthly relational and mood themes

## Guidance

- Use psychological language, not deterministic predictions
- Distinguish immediate triggers from longer developmental arcs
- Prefer chart facts from Stella output over generalized cookbook meanings

## Self-Validation Check

Before outputting, verify:

- [ ] Timing claims come from an existing Stella command
- [ ] Transit dates and return dates match the returned payload
- [ ] Psychological framing stays grounded in actual chart data
- [ ] Unsupported techniques are clearly labeled as reference-only if mentioned
- [ ] Final claims pass the `validation` skill

If any check fails, mark output as NEEDS_REVIEW.

## Related Skills

- `modern-natal` - natal baseline
- `modern-synastry` - relationship timing context
- `validation` - blocking claim verification
