---
name: validation
description: "Validate structured astrology claims against a normalized Stella chart payload. Blocking shared contract for Codex, Claude, and shell workflows."
load_pattern:
  always: "chart payload JSON + claims array"
---

# STELLA Validation

## Purpose

Validate agent-generated claims against the current Stella CLI JSON surface. This skill is the shared blocking contract across Codex, Claude, and plain CLI workflows: if validation fails, the agent must fix the claims and re-run validation before responding.

## Tool Surface

Use the Stella CLI validator instead of markdown inputs or ad hoc reasoning checks:

```bash
stella validate claims --chart-file chart.json --claims-file claims.json --compact
```

Supported input patterns:

```bash
cat bundle.json | stella validate claims --stdin --compact
cat claims.json | stella validate claims --stdin --chart-file chart.json --compact
cat chart.json | stella validate claims --stdin --claims-file claims.json --compact
```

The CLI returns normalized JSON with:

- `status`
- `type=validate`
- `result.summary.validation_status`
- per-claim validation details

This skill is the portable workflow gate. It does not depend on a separate plugin command layer.

Codex note:

- Codex may also install a Bash hook reminder for `stella` commands.
- That hook is additive only and never replaces this shared validation contract.

## Required Inputs

- A normalized Stella chart payload from a command such as:
  - `stella chart natal --compact`
  - `stella chart solar-return --compact`
  - `stella chart lunar-return --compact`
  - `stella chart synastry --compact`
- A structured claims array

## Claims Format

Prefer structured claims over freeform delineation text. Minimum example:

```json
[
  { "type": "ruler", "subject": "Aries", "value": "Mars" },
  { "type": "sect", "value": "NOCTURNAL" }
]
```

Bundle format for `--stdin`:

```json
{
  "chart": { "...": "normalized stella chart payload" },
  "claims": [
    { "type": "ruler", "subject": "Aries", "value": "Mars" }
  ]
}
```

## When to Use

Run this skill after producing astrology claims and before final output:

1. Generate chart data with Stella CLI
2. Produce structured claims from the interpretation
3. Run `stella validate claims`
4. If validation fails, revise claims
5. Re-run validation
6. Only finalize once validation passes

Validation boundary:

- validation only covers claims that map to the current STELLA chart payload and validator logic
- passing validation does not authorize unsupported chart types or doctrine-only skills to be presented as computed outputs

## Validation Categories

The validator currently checks structured claim types such as:

- ruler claims
- house placement claims
- aspect claims
- dignity claims
- sect claims
- timing claims when enough chart context is present

## Output Contract

Treat validation as passed only when:

- `status` is `OK`
- `type` is `validate`
- `result.summary.validation_status` is `PASSED`

Treat validation as blocking when:

- `result.summary.validation_status` is not `PASSED`
- any claim returns an error that changes the interpretation

## Example Workflow

```bash
stella chart natal --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --compact > chart.json
printf '%s\n' '[{"type":"ruler","subject":"Aries","value":"Mars"}]' > claims.json
stella validate claims --chart-file chart.json --claims-file claims.json --compact
```

## Self-Validation Check

Before outputting, verify:

- [ ] Claims are structured JSON, not only prose
- [ ] Chart input comes from the current Stella CLI payload format
- [ ] Validation status is `PASSED`
- [ ] Any failed claim has been corrected and re-validated
- [ ] Final response does not contradict validated chart facts

If any check fails, mark output as NEEDS_REVIEW.
