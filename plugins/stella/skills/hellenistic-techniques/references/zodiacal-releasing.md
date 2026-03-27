---
name: zodiacal-releasing
description: "Zodiacal Releasing from Lot of Fortune or Spirit. Reference technique only unless Stella exposes a dedicated CLI command."
load_pattern:
  required: "normalized Stella natal payload plus validated lot positions"
---

# Zodiacal Releasing

Build time-lord timeline from Lot of Fortune or Spirit using standard zodiacal period lengths with L1/L2/L3/L4 subperiods.

## When to Apply

- Client asks about zodiacal releasing
- "Releasing from Fortune/Spirit"
- Peak periods or "loosing of the bond"
- Time lords or life chapters based on lots

## Required Inputs

- Birth date, time, location (timezone matters)
- Zodiac choice (tropical or sidereal)
- Lot choice (Fortune or Spirit)
- Level depth (L1 only, or L1+L2/L3/L4)

## Step-by-Step Workflow

### Step 1: Confirm Chart Framework
- Note zodiac (tropical vs sidereal) and house system (whole sign preferred)
- Determine sect if lot formulas require it
- Load `sect-evaluation.md` if needed

### Step 2: Prefer Lots from Existing Natal Report
- Extract Fortune/Spirit from Arabic Lots table if available
- Keeps Zodiacal Releasing consistent with report's lot computation

### Step 3: Compute Lot if Missing
- Use `stella arabic lots --compact` or the `arabic-lots` skill for validated lot computation
- If strict traditional formulas needed, compute manually

### Step 4: Set Starting Sign
- Starting sign = sign of chosen lot
- This is first releasing period (L1 start)

### Step 5: Generate L1 Periods (Years)
- Walk zodiac in order using period table
- Convert sign periods to years for L1
- Apply **Loosing of the Bond** when period ends in Cancer or Capricorn

### Step 6: Generate Subperiods (Optional)
- L2 uses same sign sequence + period table, but in **months**
- L3 uses **days**; L4 uses **hours**
- Nest subperiods inside selected L1 window(s)

### Step 7: Interpret Each Period
- Use sign meaning + ruling planet condition (dignity/sect/aspects)
- Identify **peak periods** (angular signs from the Lot)
- Load if needed:
  - `essential-dignities.md`
  - `aspect-doctrine.md`

### Step 8: Deliver Output
- Compact timeline with dates, sign, ruler, one-line theme
- Load `jargon-translator.md` for plain language

## Output Structure

```markdown
## Zodiacal Releasing (Lot of Fortune | Spirit)
Framework: [tropical/sidereal], [house system], [sect if relevant]

### L1 (Major Periods)
| Start | End | Sign | Ruler | Notes |
|------:|-----|------|-------|-------|

### L2 (Subperiods) — [selected L1 window]
| Start | End | Sign | Ruler | Peak? | Notes |
|------:|-----|------|-------|-------|------|

### Timing Highlights
- [Date range]: [Theme, in plain language]
```

## Quality Checks

- [ ] Lot computed with correct birth data and timezone
- [ ] Starting sign matches Lot's sign
- [ ] Period table applied correctly (sign order + durations)
- [ ] Loosing of the Bond applied at Cancer/Capricorn endpoints
- [ ] L2/L3 units scaled correctly (months/days)
- [ ] Output dates are contiguous (no gaps/overlaps)

## Core Techniques Referenced

- `arabic-lots` — lot computation
- `sect-evaluation.md` — sect determination
- `essential-dignities.md` — ruler strength
- `aspect-doctrine.md` — ruler aspects
- `jargon-translator.md` — plain language

## Philosophy

1. **Sign sequence matters** - Fixed zodiacal order, not house sequence
2. **Loosing of the Bond critical** - Cancer/Capricorn endpoints = major transitions
3. **Peak periods = angular signs** - 1st, 4th, 7th, 10th from Lot
4. **Nested levels reveal precision** - L1 (years) → L2 (months) → L3 (days) → L4 (hours)
