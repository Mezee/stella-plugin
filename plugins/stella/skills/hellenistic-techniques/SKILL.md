---
name: hellenistic-techniques
description: "Core Hellenistic astrological techniques including sect, dignities, aspects, profections, transits, and zodiacal releasing. Progressive disclosure from foundational to advanced techniques."
tradition: hellenistic
techniques:
  - sect-evaluation
  - essential-dignities
  - aspect-doctrine
  - nodal-doctrine
  - decision-weights
  - jargon-translator
  - plain-english-synthesis-v2
  - profections
  - transits
  - zodiacal-releasing
progressive-disclosure:
  step-1: Load natal chart and evaluate sect
  step-2: Assess essential dignities of significators
  step-3: Apply aspect doctrine with orbs and reception
  step-4: Consider nodal axis for karmic context
  step-5: Apply decision weights for synthesis
  step-6: Apply timing techniques (profections, transits, zodiacal releasing)
  step-7: Translate technical jargon to plain language
output-format:
  type: structured
  sections:
    - sect-analysis
    - dignity-assessment
    - aspect-patterns
    - timing-indicators
    - synthesis
---

# Hellenistic Techniques

Core astrological techniques from the Hellenistic tradition (2nd century BCE - 7th century CE), including foundational doctrines and timing methods.

## Tool Surface

Current Stella CLI commands that map directly to Hellenistic workflows:

```bash
stella chart natal --house-system whole_sign --zodiac-framework tropical --compact
stella chart context --house-system whole_sign --zodiac-framework tropical --compact
stella timing transits --house-system whole_sign --zodiac-framework tropical --compact
stella validate claims --chart-file chart.json --claims-file claims.json --compact
```

Reference-only techniques:

- `profections`
- `zodiacal-releasing`

These remain valid doctrine references in `references/`, but they are not currently exposed as first-class Stella CLI commands. Do not present them as toolable CLI steps unless the command surface is added later.

Operational boundary:

- treat natal/context/transits/validate as the only tool-backed Hellenistic CLI surface in the current plugin
- treat profections and zodiacal releasing as doctrine only
- do not route agents into electional, horary, or mundane verdicts as computed outputs unless matching STELLA commands are added

## When to Apply

Load specific techniques progressively based on delineation step:

### Foundational Techniques (Always)
- **Step 1**: sect-evaluation - Day/night chart assessment
- **Step 2**: essential-dignities - Ruler strength by sign
- **Step 3**: aspect-doctrine - Orbs, reception, weighting
- **Step 4**: nodal-doctrine - Karmic context, evolutionary direction
- **Step 5**: decision-weights - Synthesis hierarchy

### Timing Techniques (When requested)
- **Step 6**: transits - Current planetary movements via Stella CLI
- **Step 6**: profections - Reference-only annual timing method
- **Step 6**: zodiacal-releasing - Reference-only lot-based period system

### Output (Final step)
- **Step 7**: jargon-translator + plain-english-synthesis-v2 - Plain language conversion with coaching style

## Technique Reference Files

All technique files located in `references/`:

| File | Purpose | Priority |
|------|---------|----------|
| `sect-evaluation.md` | Day/night chart assessment | HIGH |
| `essential-dignities.md` | Planetary strength by sign | HIGH |
| `aspect-doctrine.md` | Aspect orbs, reception, weighting | HIGH |
| `nodal-doctrine.md` | Lunar nodes interpretation | MEDIUM |
| `decision-weights.md` | Synthesis hierarchy | CRITICAL |
| `jargon-translator.md` | Plain language conversion | HIGH |
| `plain-english-synthesis-v2.md` | Canonical client tone + output contract | HIGH |
| `profections.md` | Annual timing technique | MEDIUM |
| `transits.md` | Current planetary positions | MEDIUM |
| `zodiacal-releasing.md` | Lot-based periods | ADVANCED |
| `timing-techniques.md` | General timing concepts | MEDIUM |

## Quick Reference

### Sect Evaluation
```
Day chart → Sun, Jupiter, Saturn in-sect (stronger)
Night chart → Moon, Venus, Mars in-sect (stronger)
Mercury → Neutral (no sect preference)
```

### Essential Dignities
```
Domicile/Exaltation → Natural ease, maximum strength
Detriment/Fall → Compensation required, remediation focus
Peregrine → Neutral, depends on aspects/house
```

### Aspect Orbs
```
≤2° → Highest weight (immediate impact)
≤3° → High weight (strong influence)
3-5° → Medium weight (supportive)
>5° → Background (context only)
```

### Decision Weights
```
Highest: Anchor sign/degree, ruler dignities, sect, tight aspects
Medium: Dispositor chains, decan rulers, aspects 3-5°
Lower: Loose aspects, minor bodies, natural resonance
```

## Validation

Before applying techniques, verify:
- [ ] Chart data is complete (date, time, location)
- [ ] Tradition is set to hellenistic
- [ ] House system is whole sign
- [ ] Zodiac is tropical
- [ ] Tool-driven claims come from an existing Stella CLI command

## Related Skills

- `hellenistic-natal` - Natal chart analysis
- `hellenistic-mundane` - World events
- `hellenistic-horary` - Question charts
- `hellenistic-electional` - Timing events
- `validation` - Quality checks
