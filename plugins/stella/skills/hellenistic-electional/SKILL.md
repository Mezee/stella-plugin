---
name: hellenistic-electional
description: "Reference-only Hellenistic electional doctrine for selecting auspicious times. Do not treat this as a computed STELLA workflow."
tradition: hellenistic
chart-type: electional
required-skills:
  - hellenistic-techniques
progressive-disclosure:
  step-1: Clarify the undertaking and desired outcome
  step-2: Review electional criteria as doctrine
  step-3: Identify what chart data would be required
  step-4: State current STELLA tool limitations
validation: validation
output-format:
  type: structured
  sections:
    - doctrine-overview
    - required-chart-data
    - evaluation-criteria
    - current-tool-limitations
---

# Hellenistic Electional Doctrine

## Status

This skill is reference-only.

Use it to explain Hellenistic electional criteria and to structure a future election workflow. Do not produce computed judgments, ranked time recommendations, or chart-specific verdicts unless a matching STELLA command exists.

## When to Apply

Use this skill for:
- business ventures
- marriages and partnerships
- medical procedures
- travel departures
- legal filings
- real estate actions

## Current STELLA Limitation

STELLA does not currently expose an election-search or election-chart command. That means this skill may explain doctrine, but it must not present a recommended election time as if the CLI computed it.

## Required Data For A Real Election Workflow

To operationalize electional work safely, a future STELLA command would need:
- a requested topic or undertaking
- a date range or time window
- a location and timezone
- chart generation for candidate moments
- validation rules for electional criteria

## Reference Criteria

### Fortify the Ascendant
- Ascendant ruler strong by dignity or condition
- Benefics supporting the Ascendant
- Malefics cadent or otherwise mitigated

### Moon Considerations
- Moon applying to relevant benefics or significators
- Moon not void of course when possible
- Moon not severely afflicted

### Match The House To The Matter
- 2nd for finances
- 7th for marriage/contracts
- 9th for travel/publishing
- 10th for career/public reputation

### Avoid Major Afflictions
- severely afflicted significators
- combust key planets
- badly placed malefics dominating the matter

## Safe Output Pattern

Allowed:
- explain what would make an election stronger or weaker
- describe the chart factors that should be checked
- state what additional STELLA support is needed

Not allowed:
- "The best time is..."
- ranked candidate timestamps
- definitive chart-based election recommendations from the current plugin

## Self-Validation Check

Before outputting, verify:
- [ ] the response is framed as doctrine, not as computed STELLA output
- [ ] no specific election time is presented as tool-backed
- [ ] any mention of timing is clearly labeled hypothetical or future-work

If any check fails, mark output as NEEDS_REVIEW.
