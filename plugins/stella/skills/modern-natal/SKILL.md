---
name: modern-natal
description: "Psychological natal chart interpretation using Placidus houses and the current Stella CLI chart payload."
tradition: modern
chart-type: natal
techniques:
  - psychological-interpretation
  - placidus-houses
  - outer-planets
  - chiron-analysis
  - asteroid-integration
required-skills:
  - modern-techniques
  - validation
progressive-disclosure:
  step-1: Load natal chart with Placidus houses
  step-2: Identify Sun, Moon, and Ascendant
  step-3: Analyze house placements and chart ruler
  step-4: Integrate outer planets as generational and transformative forces
  step-5: Examine Chiron where available in context
  step-6: Synthesize psychological profile and archetypal patterns
validation: validation
output-format:
  type: structured
  sections:
    - psychological-profile
    - core-identity
    - emotional-nature
    - outer-planet-influence
    - house-themes
    - aspect-patterns
    - developmental-path
---

# Modern Natal Analysis

## When to Apply

Use this skill for:

- self-understanding and psychological insight
- life purpose and personal development
- career direction and life calling
- relationship patterns
- spiritual or archetypal themes

## Tool Surface

Primary chart command:

```bash
stella chart natal --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --house-system placidus --zodiac-framework tropical --compact
```

Use `validation` before final output.

Only treat returned chart placements and aspects as tool-backed facts. Do not present unsupported progressions, composites, or speculative bodies as computed STELLA output.

## Core Identity Analysis

### The Big Three

- Sun sign: core identity and conscious direction
- Moon sign: emotional nature and conditioning
- Ascendant: persona, style, and chart ruler pathway

Use the Stella payload’s `result.planets`, `result.houses`, `result.asc`, `result.mc`, and `result.aspects` as the source of truth.

## Outer Planet Integration

Interpret:

- Uranus as awakening and disruption
- Neptune as dissolution and inspiration
- Pluto as transformation and power

Modern readings may mention additional bodies only if they are available in the current chart context. Do not invent unsupported chart data.

## House System

Modern natal work in Stella should use:

- `--house-system placidus`
- `--zodiac-framework tropical`

## Interpretation Guidelines

- Use growth-oriented, non-deterministic language
- Include both shadow and integrated expressions
- Emphasize conscious choice over fate
- Favor synthesis over exhaustive cookbook interpretation

## Self-Validation Check

Before outputting, verify:

- [ ] Chart came from `stella chart natal`
- [ ] House system is `placidus`
- [ ] Zodiac framework is `tropical`
- [ ] Sun, Moon, Ascendant, and chart ruler are accurately identified
- [ ] Outer planet interpretations are grounded in returned chart data
- [ ] Final claims pass the `validation` skill

If any check fails, mark output as NEEDS_REVIEW.

## Related Skills

- `modern-techniques` - transits and return-chart support
- `modern-synastry` - relationship comparison
- `validation` - blocking claim verification
