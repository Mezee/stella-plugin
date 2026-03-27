---
name: arabic-natal
description: "Natal chart analysis using Arabic/medieval techniques with tropical zodiac, whole sign houses, and Arabic Lots."
tradition: arabic
chart-type: natal
required-skills:
  - arabic-lots
  - validation
progressive-disclosure:
  step-1: Load natal chart with tropical zodiac and whole sign houses
  step-2: Calculate Arabic Lots from the Stella CLI
  step-3: Assess traditional rulerships, dignity, and sect
  step-4: Apply whole sign house analysis
  step-5: Synthesize medieval interpretation
validation: validation
output-format:
  type: structured
  sections:
    - chart-fundamentals
    - arabic-lots
    - planetary-conditions
    - house-analysis
    - synthesis
---

# Arabic Natal Chart Analysis

## When to Apply

- Traditional natal chart reading with medieval techniques
- Questions about fortune, spirit, direction, or life path
- Work that requires Arabic Lots alongside whole sign analysis
- Event-oriented interpretation rather than psychological framing

## Tool Surface

Use the current Stella CLI as the chart source:

```bash
stella chart natal --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --house-system whole_sign --zodiac-framework tropical --compact
stella arabic lots --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --house-system whole_sign --zodiac-framework tropical --lots fortune,spirit,amoris,fidei --compact
```

Use `validation` before final output.

Only treat natal placements and requested lots returned by the current CLI as tool-backed facts. Do not present unsupported medieval timing or derived-lot methods as computed STELLA output.

## Workflow

### Step 1: Verify Traditional Framework

Confirm Arabic tradition parameters from the chart payload:

- Zodiac: tropical
- Houses: whole sign
- Planets emphasized in interpretation: Saturn through Moon
- Modern planets may appear in payload but should not drive the reading

### Step 2: Calculate Arabic Lots

Use `arabic-lots` to obtain the structured lot output.

Primary lots:

1. Part of Fortune
2. Part of Spirit
3. Optional supporting lots such as Love and Faith when relevant

If Basis or another derived lot is needed and not returned directly by the CLI, calculate it as a secondary reasoning step and clearly mark it as derived from validated inputs.

### Step 3: Assess Traditional Rulerships

Evaluate:

- domicile and exaltation
- detriment and fall
- sect alignment
- accidental dignity by house placement

### Step 4: Apply Whole Sign House Analysis

Analyze:

1. sign on the house
2. traditional ruler
3. planets in house
4. ruler condition
5. lot placements by house and ruler

### Step 5: Synthesize Medieval Interpretation

Prioritize:

1. 1st house ruler and sect
2. Fortune and Spirit
3. angular houses
4. strongest dignified traditional planets

## Output Format

### Chart Fundamentals

- Zodiac: Tropical
- House System: Whole Sign
- Sect: Day or Night
- Traditional emphasis: Seven classical planets

### Arabic Lots

- Part of Fortune: sign, degree, house, ruler
- Part of Spirit: sign, degree, house, ruler
- Additional lots only when materially relevant

### Planetary Conditions

- dignity state
- sect relationship
- angular/succedent/cadent condition
- notable afflictions or supports

### House Analysis

- sign on house
- ruler placement
- planets present
- lot activations if relevant

### Synthesis

- primary life themes
- strengths
- challenges
- practical recommendations

## Self-Validation Check

Before outputting, verify:

- [ ] Chart came from `stella chart natal` with `whole_sign` and `tropical`
- [ ] Lot data came from `stella arabic lots`
- [ ] Interpretation emphasizes traditional planets and rulerships
- [ ] Whole sign logic is used consistently
- [ ] Any unsupported medieval technique is labeled as doctrine or derived reasoning
- [ ] Final claims pass the `validation` skill

If any check fails, mark output as NEEDS_REVIEW.

## Related Skills

- `arabic-lots` - structured lot computation
- `hellenistic-techniques` - shared traditional doctrine references
- `validation` - blocking claim verification
