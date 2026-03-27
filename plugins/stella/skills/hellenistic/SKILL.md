---
name: hellenistic
description: Multi-step Hellenistic specialty workflow for doctrine-first electional triage, horary intake, and conservative mundane analysis without pretending unsupported chart types are computed by the CLI.
tradition: hellenistic
required-cli:
  - stella timing transits
  - stella chart solar-return
  - stella chart lunar-return
  - stella validate claims
---

# Hellenistic Specialty Workflow

Apply this skill when the work stays inside a Hellenistic frame and goes beyond direct natal or synastry interpretation into specialty judgment.

## When to Apply

- triage an electional window without pretending the CLI can search timestamps
- structure a horary intake around the moment the question is understood
- give conservative, regional mundane analysis without deterministic forecasting

## Required CLI

- `stella validate claims --compact`

## Supporting CLI

- `stella timing transits --house-system whole_sign --zodiac-framework tropical --compact`
- `stella chart solar-return --compact`
- `stella chart lunar-return --compact`

Use supporting CLI only when a computed transit or return chart materially sharpens a claim. Do not imply that these commands compute electional, horary, or mundane charts directly.

## References

Load only the reference files needed for the task:

- `references/techniques/`

High-value files include:

- `references/techniques/sect-evaluation.md`
- `references/techniques/essential-dignities.md`
- `references/techniques/aspect-doctrine.md`
- `references/techniques/decision-weights.md`
- `references/techniques/jargon-translator.md`
- `references/techniques/profections.md` as doctrine-only, not computed output
- `references/techniques/zodiacal-releasing.md` as doctrine-only, not computed output

## Workflow Overview

1. Select the Hellenistic specialty mode: electional, horary, or mundane.
2. Freeze the intake fields before judging.
3. Apply Hellenistic doctrine using only the mode-specific section below.
4. Pull supporting CLI only when it strengthens a claim the CLI actually computes.
5. Keep CLI-backed statements structured enough for `stella validate claims`.
6. Mark doctrine-first conclusions as doctrinal guidance or human-review material when the CLI cannot compute them directly.

## Electional Workflow

Use this path for doctrine-first electional triage, not timestamp picking.

### Required Inputs

- `undertaking`
- `desired_outcome`
- `time_window`
- `location`
- `timezone`
- `action_characteristics`

### Steps

1. Clarify the matter and the intended outcome.
2. Map the matter to the relevant significators.
3. Evaluate Ascendant, ruler, Moon, benefics, and matter ruler inside the proposed window.
4. Use supporting transits or returns only if they add real computed context.
5. Return structured criteria, hard failures, soft warnings, and review flags.

### Output Contract

- `matter`
- `window`
- `criterion_results`
- `hard_failures`
- `soft_warnings`
- `doctrinal_notes`
- `human_review_required`

## Horary Workflow

Use this path for doctrine-first horary intake and testimony review.

### Required Inputs

- `question_text`
- `question_understood_at`
- `question_received_at`
- `judgment_location`
- `delivery_channel`
- `question_revision_history`
- `topic_map`

### Steps

1. Freeze the chart moment at `question_understood_at`.
2. Record the received time separately as audit metadata.
3. Assign significators and check radicality conditions.
4. Evaluate testimonies, receptions, perfection, prohibition, and frustration.
5. Use supporting CLI only for ancillary timing context, never as a substitute for a horary chart engine.
6. Return structure and review flags rather than a fake tool-backed verdict.

### Output Contract

- `question_moment_used`
- `location_used`
- `radicality_flags`
- `significators`
- `testimonies`
- `timing_method_used`
- `needs_review`
- `status`

## Mundane Workflow

Use this path for conservative ingress, eclipse, syzygy, and polity-level analysis.

### Required Inputs

- `event_type`
- `timestamp`
- `location`
- `jurisdiction`
- `chart_basis`
- `sign_or_degree`
- `activation_window`

### Steps

1. Confirm the event class, timestamp, and jurisdiction.
2. Frame the chart basis and active time window.
3. Read dominant testimonies through rulers, luminaries, benefics, and malefics.
4. Use supporting CLI only when it adds genuine computed timing context.
5. Keep the interpretation regional, tagged, and probabilistic.

### Output Contract

- `event_class`
- `chart_basis`
- `jurisdiction`
- `active_time_window`
- `dominant_testimonies`
- `doctrine_tags`
- `confidence_tier`

## Boundary

- Do not treat natal or synastry as plugin skills; use direct CLI plus the Hellenistic agent for those paths.
- Do not present profections or zodiacal releasing as computed STELLA outputs.
- Do not present transit or return-chart context as a dedicated electional, horary, or mundane chart engine.
- Do not output a single “best time” from the current electional surface.
- Do not present horary verdicts as tool-backed CLI output from the current STELLA surface.
- Do not present deterministic world-event forecasting as tool-backed STELLA output.
- Do not let non-validated prose override validated chart facts.
