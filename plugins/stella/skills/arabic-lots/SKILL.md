---
name: arabic-lots
description: "Compute Arabic Lots from the Stella CLI and use the normalized JSON result in natal or timing workflows."
load_pattern:
  required: "birth data or a Stella chart payload context"
---

# Arabic Lots

## Purpose

Compute Arabic Lots with the current Stella CLI instead of legacy external scripts or markdown-only chart files.

## Tool Surface

Primary command:

```bash
stella arabic lots --name "Avery Example" --date "1990-06-15" --time "14:30" --lat 40.7128 --lng -74.0060 --tz "America/New_York" --lots fortune,spirit --compact
```

JSON input also works:

```bash
cat birth.json | stella arabic lots --stdin --compact
```

The CLI returns normalized JSON with:

- `type=arabic_lots`
- `input.lots`
- `result.lots`

Only treat these returned lot positions as tool-backed facts. Do not present unsupported derived lots or activation logic as computed STELLA output unless they were explicitly derived and labeled as such.

## Supported Lots

- `fortune`
- `spirit`
- `amoris`
- `fidei`

Default request if omitted:

- `fortune,spirit`

## Required Inputs

- Birth date/time
- Latitude and longitude
- IANA timezone string

For Arabic workflows, prefer:

- `--house-system whole_sign`
- `--zodiac-framework tropical`

## Workflow

1. Call `stella arabic lots --compact`
2. Read `result.lots`
3. Interpret sign, degree, and house placement for each requested lot
4. Reuse the same birth data across natal and timing steps

## Output Expectations

Use the JSON result as the source of truth, then render any report table you need.

Suggested reporting fields:

- lot name
- sign
- degree
- house
- ruler

## Quality Checks

- [ ] Timezone string is valid
- [ ] Requested lots match supported lot names
- [ ] Output comes from `type=arabic_lots`
- [ ] Interpretation uses the returned sign, degree, and house rather than recomputing manually
- [ ] Unsupported lot techniques are labeled as derived reasoning, not CLI output

## Related Skills

- `arabic-natal` - Arabic/medieval natal synthesis
- `validation` - claim verification before final output
