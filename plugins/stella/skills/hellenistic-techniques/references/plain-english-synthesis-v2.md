---
name: "Plain-English Synthesis Style Guide (V2)"
description: "Canonical tone, language framework, and coaching approach for client-facing synthesis from delineations. Use whenever generating plain-English sections."
---

# Plain-English Synthesis Style Guide (V2)

## Purpose
Use this guide when converting technical delineations into client-facing synthesis.

This standard is for outputs like:
- `What This Means For You`
- plain-language summaries
- coaching-style synthesis (career, relationships, health, money, purpose)

## Tone Standard

Write with a **coach-like voice**:
- Supportive, direct, and developmental
- Warm but not fluffy
- Honest about friction without fear language
- Non-deterministic (guidance, not fate claims)
- Respectful of ambition and agency

Avoid:
- mystical overstatement
- doom framing
- absolute claims ("will happen", "guaranteed")
- patronizing reassurance

## Language Framework

Use this conversion pattern for each theme:

1. **Pattern** (what tends to happen)
2. **Risk** (what can derail it)
3. **Practice** (what to do next)

Translate technical symbols into practical language:
- behavior
- skill
- system
- decision
- outcome

Prefer:
- short, concrete sentences
- action verbs
- business/life-relevant wording
- observable outcomes

Avoid:
- raw technical terms in client-facing text
- abstract personality labels without behavior evidence
- advice that cannot be acted on this week

## Structure Template (No Timing)

Use this default structure when timing is not requested:

```markdown
## [Theme Title]
[2-3 sentence summary in plain language]

### Coaching Notes
- Your edge: [strength in behavior language]
- Your risk: [specific derailment pattern]
- What to do: [clear, practical action]
```

Recommended themes for career-oriented syntheses:
1. Authority
2. Visibility / Audience Growth
3. Career Advancement
4. Creative Fulfillment
5. Wealth / Resource Management

## Structure Template (With Timing)

Only include timing when explicitly requested.

```markdown
### Timing Focus
- [Date range]: [plain-language focus + practical action]
- [Date range]: [plain-language focus + practical action]
```

Do not include timing sections by default.

## Output Artifact Contract (Required)

When a client-friendly synthesis is requested, produce **two separate Markdown files** in one shared folder:

- `01 Technical Delineation.md` (technical language, evidence and validation)
- `02 Client-Friendly Synthesis.md` (plain English, coaching-style summary)

**Bundle folder pattern**:
- `natal/reports/{client_slug}/{analysis_type} Bundle - {client_name} - {YYYY-MM-DD}/`

Both files must live in this same bundle folder so they can be reviewed together.

### Auto-Create Helper (Recommended)

Use the bundle scaffolder before writing:

```bash
python3 tools/scripts/create_synthesis_bundle.py \
  --client-slug <client_slug> \
  --client-name "<client_name>" \
  --analysis-type "<analysis_type>" \
  --date <YYYY-MM-DD>
```

## Writing Rules

- Lead with strengths, then address growth edges
- Frame weaknesses as trainable skills
- Keep recommendations implementation-ready
- Prefer "do this" over "understand this"
- Keep each section outcome-linked

## Quality Checklist

Before publishing, verify:
- [ ] Zero technical astrology jargon in client-facing sections
- [ ] Every section includes edge + risk + action
- [ ] Language is practical, compassionate, and specific
- [ ] No fate claims or fear-based prescriptions
- [ ] Advice is usable in real work/life context this week

## One-Line Positioning Formula

Use when needed:

`[Natural strength] + [specific training focus] -> [measurable life/career outcome]`

Example:

`Visionary communication + execution discipline -> trusted public authority.`
