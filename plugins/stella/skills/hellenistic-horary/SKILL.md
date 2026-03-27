---
name: hellenistic-horary
description: "Reference-only Hellenistic horary doctrine for question charts. Do not treat this as a computed STELLA workflow."
tradition: hellenistic
chart-type: horary
required-skills:
  - hellenistic-techniques
progressive-disclosure:
  step-1: Clarify the question type
  step-2: Explain horary judgment criteria
  step-3: Identify the missing chart requirements
  step-4: State current STELLA tool limitations
validation: validation
output-format:
  type: structured
  sections:
    - doctrine-overview
    - required-question-chart-data
    - judgment-criteria
    - current-tool-limitations
---

# Hellenistic Horary Doctrine

## Status

This skill is reference-only.

Use it to explain how horary would be judged and what chart data would be needed. Do not produce computed horary judgments, yes/no verdicts, or timing predictions unless a matching STELLA horary command exists.

## When to Apply

Use this skill for:
- specific questions
- binary questions
- missing-object questions
- timing questions
- choice questions

## Current STELLA Limitation

Horary requires a chart cast for the exact moment the question is sincerely asked and understood. STELLA does not currently expose a horary chart-casting or horary-validation workflow, so this plugin cannot safely produce tool-backed horary judgments.

## Required Data For A Real Horary Workflow

To operationalize horary safely, a future STELLA command would need:
- the exact question timestamp
- the location and timezone of the judgment moment
- a dedicated horary chart payload
- horary-specific validation for significators, radicality, application, and timing

## Reference Criteria

### Radicality
- Ascendant degree fit to judge
- Moon not void or badly compromised
- chart appropriate to the question

### Significators
- Ascendant ruler and Moon for querent
- relevant house ruler for quesited
- receptions and applications between significators

### Judgment Factors
- application and separation
- translation or collection of light
- prohibition and frustration
- dignity and debility of significators

## Safe Output Pattern

Allowed:
- explain how a horary astrologer would structure the judgment
- explain what information is needed for a proper horary chart
- describe how significators would be chosen

Not allowed:
- "Yes, it will happen"
- "The lost item is in..."
- computed horary timing claims from the current plugin

## Self-Validation Check

Before outputting, verify:
- [ ] the response is framed as doctrine, not computed judgment
- [ ] no horary verdict is presented as STELLA-backed
- [ ] the exact question-moment requirement is made explicit

If any check fails, mark output as NEEDS_REVIEW.
