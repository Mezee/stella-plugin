---
name: hellenistic-mundane
description: "Reference-only Hellenistic mundane doctrine for ingresses, eclipses, conjunctions, and collective events. Do not treat this as a computed STELLA workflow."
tradition: hellenistic
chart-type: mundane
required-skills:
  - hellenistic-techniques
progressive-disclosure:
  step-1: Clarify the event class
  step-2: Explain mundane criteria as doctrine
  step-3: Identify required chart/event data
  step-4: State current STELLA tool limitations
validation: validation
output-format:
  type: structured
  sections:
    - doctrine-overview
    - required-event-data
    - judgment-criteria
    - current-tool-limitations
---

# Hellenistic Mundane Doctrine

## Status

This skill is reference-only.

Use it to explain mundane astrology concepts and what inputs a proper workflow would require. Do not produce computed ingress, eclipse, or world-event judgments unless a matching STELLA command exists.

## When to Apply

Use this skill for:
- world events
- political shifts
- natural disasters
- economic cycles
- leadership transitions
- collective phenomena

## Current STELLA Limitation

STELLA does not currently expose mundane chart-generation workflows for ingresses, eclipses, great conjunctions, or similar event charts. This skill may explain doctrine, but it must not present computed mundane verdicts as if they came from the current plugin.

## Required Data For A Real Mundane Workflow

To operationalize mundane work safely, a future STELLA command would need:
- the event type such as ingress or eclipse
- the exact event timestamp
- a location or regional framework
- event-chart generation
- validation rules for mundane-specific claims

## Reference Criteria

### Ingress Charts
- Aries, Cancer, Libra, and Capricorn ingresses
- angle rulers and benefic/malefic testimony

### Eclipses
- eclipse sign and degree
- angularity and rulers
- later activation by transits

### Great Conjunctions
- Saturn-Jupiter conjunctions
- sign and element shifts
- house placement and regional symbolism

## Safe Output Pattern

Allowed:
- explain how mundane astrologers approach these charts
- describe what data would be needed to judge an ingress or eclipse
- identify what STELLA would need before this becomes operational

Not allowed:
- computed forecasts for collective events from the current plugin
- claims that a mundane event chart was generated when it was not
- timeline judgments presented as validated STELLA output

## Self-Validation Check

Before outputting, verify:
- [ ] the response is framed as doctrine, not as computed event analysis
- [ ] no ingress/eclipses/conjunction forecast is presented as tool-backed
- [ ] current STELLA limitations are stated clearly

If any check fails, mark output as NEEDS_REVIEW.
