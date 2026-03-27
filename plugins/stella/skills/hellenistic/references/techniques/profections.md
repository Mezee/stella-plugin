---
name: profections
description: "Sign-first annual profections (Abu Mashar): prioritize profected sign planets and lots over house topics. Reference technique; not currently a first-class Stella CLI command."
load_pattern:
  required: "normalized Stella natal chart payload"
---

# Annual Profection Sign-First Method

Apply sign-first approach to annual profections: prioritize profected sign contents over house topics for sharper year themes.

## When to Apply

- Client asks about "Xth house profection year" (correct to sign-first)
- "What sign is my profection year?"
- "Sign-based profections" or "Abu Mashar method"
- "How do I interpret my profection year properly?"

## Required Chart Data

**Essential**:
- Ascendant sign (Whole Sign framework)
- Age or profection year (birthday-to-birthday)

**Strongly preferred**:
- Full natal chart (planets + lots)
- House placements for secondary context

## Core Principle: Sign First, House Later

Use this hierarchy every time:

1. **Planets or lots in profected sign** (primary themes)
2. **Ruler of profected sign** (secondary themes)
3. **Activated house topics** (tertiary background)

If profected sign is empty, treat sign ruler as primary indicator.

## Step-by-Step Method

### Step 1: Compute Profected Sign
Count by Whole Sign from Ascendant. Repeats every 12 years.

### Step 2: Name Year by Sign (Not House)
State as "Taurus profection year," not "12th house profection year."

### Step 3: Inventory Planets and Lots in Profected Sign
Anything in the sign = main storyline. Rank by relevance/condition if multiple bodies.

### Step 4: Assess Sign Ruler
Load if needed:
- `sect-evaluation.md`
- `essential-dignities.md`
- `aspect-doctrine.md`

Use `decision-weights.md` to prioritize ruler vs other factors.

### Step 5: Add House Topics as Tertiary Context
Mention last. Background only, not main theme.

### Step 6: Optional Solar Return Deepening
For specific manifestations, use Solar Return to describe concrete themes.

### Step 7: Synthesize in Ranked Order
Sign occupants → ruler → house topics.

## Output Structure

```markdown
## Profection Year (Sign-First)
- Profected sign: ...
- Primary themes (planets/lots in sign): ...
- Secondary themes (sign ruler): ...
- Tertiary context (house topics): ...

## Key Takeaway
- [One-sentence summary in plain language]
```

## Quality Checklist

- [ ] Profected sign computed correctly from age
- [ ] Year labeled by sign, not house
- [ ] Planets/lots in sign prioritized over ruler
- [ ] Sign ruler evaluated and weighted correctly
- [ ] House topics treated as tertiary context

## Core Techniques Referenced

- `decision-weights.md` — maintain hierarchy
- `jargon-translator.md` — plain language output
- Monthly profection subperiods currently require manual reasoning or a future Stella CLI addition

## Philosophy

1. **Sign primary, house secondary** - Abu Mashar's original method
2. **Contents over container** - What's IN the sign matters more than house topics
3. **Ruler as backup** - If sign empty, ruler becomes primary
4. **Lots count as planets** - Treat Fortune/Spirit same as planetary occupants
