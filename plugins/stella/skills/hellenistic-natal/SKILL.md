---
name: hellenistic-natal
description: "Natal chart analysis following Hellenistic tradition with whole sign houses. Progressive workflow from chart fundamentals through synthesis."
tradition: hellenistic
chart-type: natal
required-skills:
  - hellenistic-techniques
progressive-disclosure:
  step-1: Load natal chart and identify ASC/MC
  step-2: Evaluate sect (day/night chart)
  step-3: Assess chart ruler and dignities
  step-4: Analyze house placements
  step-5: Check aspect patterns
  step-6: Consider lunar nodes
  step-7: Synthesize with decision weights
  step-8: Apply timing techniques (if requested)
  step-9: Translate to plain language
validation: validation
output-format:
  type: structured
  sections:
    - chart-fundamentals
    - house-analysis
    - planetary-strength
    - aspect-patterns
    - synthesis
    - recommendations
---

# Hellenistic Natal Chart Analysis

Complete natal chart delineation using Hellenistic methods with whole sign houses.

## When to Apply

- First-time chart reading
- Annual review of natal themes
- Understanding life path and purpose
- Relationship to self-analysis

## Tool Surface

Use only the current STELLA CLI surface for tool-backed claims:

```bash
stella chart natal --house-system whole_sign --zodiac-framework tropical --compact
stella chart context --house-system whole_sign --zodiac-framework tropical --compact
stella timing transits --house-system whole_sign --zodiac-framework tropical --compact
stella validate claims --chart-file chart.json --claims-file claims.json --compact
```

Only treat natal/context/transit facts returned by these commands as tool-backed STELLA output. Do not present profections, zodiacal releasing, electional, horary, or mundane judgments as computed STELLA results unless matching commands are added later.

## Workflow

### Step 1: Chart Fundamentals
Load natal chart and identify:
- Ascendant sign and degree
- Midheaven sign
- Chart sect (diurnal/nocturnal)
- Overall chart pattern

### Step 2: House Analysis
Reference: `references/h1-house.md` through `references/h12-house.md`

For each house:
1. Note sign on cusp
2. Identify house ruler
3. Assess ruler's dignity
4. Check for planets in house
5. Evaluate aspects to cusp/ruler

### Step 3: Planetary Analysis
- Sun/Moon sect alignment
- Benefic/malefic placement
- Angular vs. cadent houses
- Essential dignities

### Step 4: Synthesis
Apply decision weights from `hellenistic-techniques` to prioritize findings.

## House Reference

All house delineations in `references/`:
- `h1-house.md` - Identity & self-expression
- `h2-house.md` - Resources & values
- `h3-house.md` - Communication & siblings
- `h4-house.md` - Home & family
- `h5-house.md` - Creativity & children
- `h6-house.md` - Health & service
- `h7-house.md` - Partnerships
- `h8-house.md` - Transformation & shared resources
- `h9-house.md` - Philosophy & travel
- `h10-house.md` - Career & status
- `h11-house.md` - Community & friends
- `h12-house.md` - Spirituality & hidden matters

## Validation Checklist

Before final output:
- [ ] ASC degree matches zodiac sign
- [ ] Chart ruler correctly identified
- [ ] Sect properly assessed
- [ ] House rulerships accurate
- [ ] Aspects within proper orbs
- [ ] Unsupported timing or doctrine-only techniques are not presented as computed STELLA output
- [ ] Final structured claims pass `validation` when they map to the current CLI surface

## Output Format

```
## Chart Fundamentals
[ASC, MC, sect overview]

## House Analysis
[Summary of key houses]

## Planetary Strengths
[Strong vs. challenged placements]

## Synthesis
[Key themes and patterns]

## Recommendations
[Actionable guidance]
```
