---
name: "Zero-Jargon Translation (Client Synthesis)"
description: "Required for final output. Zero jargon mandate: no planets/signs/houses/aspect names. Convert to behaviors, qualities, life areas. Start strengths with verbs, frame challenges as skill+nudge pairs."
---

# Zero-Jargon Translation (Client Synthesis)

## When to Use
Load this skill when creating final client-facing synthesis (plain language summary) after completing Steps 1-12 (and optional 13-14 if timing included).

**Triggers**:
- "Create client synthesis"
- "Plain language output"
- "What This Means for You section"
- After completing technical analysis
- Converting technical factors to behaviors

## Canonical Style Source

Load and follow:
- `references/plain-english-synthesis-v2.md`

This V2 guide defines tone, language framework, and coaching approach for client-facing synthesis.

## Core Principle

**Audience**: Client-facing; must contain ZERO astrological language.

**Forbidden Terms**: No planets, signs/houses, aspects, rulers/decans/dispositors, nodes/angles/degree/orb, or technique names (transits, progressions, lunar returns, synastry, SR, composite, retrograde).

**Translation Goal**: Convert astrological factors into observable behaviors, trainable skills, and actionable steps.

## Output Artifact Contract (Required)

When plain-language synthesis is requested, create a bundle folder and write two separate files:
- `01 Technical Delineation.md`
- `02 Client-Friendly Synthesis.md`

**Bundle folder pattern**:
- `natal/reports/{client_slug}/{analysis_type} Bundle - {client_name} - {YYYY-MM-DD}/`

Do not merge technical and client-facing synthesis into one file.

Run the scaffolder first:

```bash
python3 tools/scripts/create_synthesis_bundle.py \
  --client-slug <client_slug> \
  --client-name "<client_name>" \
  --analysis-type "<analysis_type>" \
  --date <YYYY-MM-DD>
```

---

## Standard Client Synthesis Format

```markdown
## What This Means for You
[2-3 sentences in plain language — no jargon]

### Your Strengths
- [Behavior-focused bullet]
- [Behavior-focused bullet]
- [3-5 total, each starting with action verb or trait]

### Where to Grow
- [Challenge + practical nudge]
- [Challenge + practical nudge]
- [3-5 total, each pairing friction with trainable skill]

### Action Plan
- **Daily**: [One concrete micro-habit, <60 seconds]
- **Weekly**: [One sustainable practice, <30 minutes]
- **Monthly**: [One milestone or review ritual]

### Timing Highlights (if applicable)
- [Date range]: [What to focus on — no astro terms]
- [Date range]: [What to focus on — no astro terms]
- [2-4 bullets maximum]

### One-Line Takeaway
**"[Core pattern] + [training focus] → [outcome]"**
```

---

## Translation Patterns (Technical → Plain Language)

### Planets → Functions/Behaviors

| Planet | Technical | Plain Language |
|--------|-----------|----------------|
| **Sun** | Sun in Leo, Sun-Moon aspect | Identity, vitality, core expression, life force, confidence |
| **Moon** | Moon in 4th, Moon-Saturn | Emotional needs, comfort, instinct, responsiveness, security |
| **Mercury** | Mercury detriment, Mercury-Jupiter | Communication, learning, daily tasks, writing, speaking, teaching |
| **Venus** | Venus exaltation, Venus-Mars | Values, aesthetics, relationships, harmony, ease, pleasure |
| **Mars** | Mars square MC, Mars in-sect | Drive, action, energy, assertion, initiation, urgency |
| **Jupiter** | Jupiter trine MC, Jupiter benefits | Expansion, vision, growth, community, teaching, big picture |
| **Saturn** | Saturn fall, Saturn-MC | Structure, discipline, boundaries, patience, long-term building |
| **Uranus** | Uranus in 2nd | Innovation, disruption, independence, unconventional methods |
| **Neptune** | Neptune-Venus | Intuition, idealism, spirituality, imagination, transcendence |
| **Pluto** | Pluto-Moon | Transformation, power, depth, intensity, shadow work |

---

### Signs → Qualities/Styles

| Sign | Technical | Plain Language |
|------|-----------|----------------|
| **Aries** | Aries ASC, Aries Mars | Initiative, directness, speed, leadership, pioneering |
| **Taurus** | Taurus Venus | Stability, patience, building, sensory engagement, resource stewardship |
| **Gemini** | Gemini Mercury | Variety, connection, communication agility, curiosity |
| **Cancer** | Cancer Moon | Emotional depth, nurturing, protection, memory, care |
| **Leo** | Leo Sun | Expression, creativity, generosity, visibility, confidence |
| **Virgo** | Virgo MC | Precision, service, analysis, editing, practical refinement |
| **Libra** | Libra Venus | Balance, harmony, partnership, aesthetics, diplomacy |
| **Scorpio** | Scorpio Pluto | Intensity, depth, transformation, power dynamics, research |
| **Sagittarius** | Sagittarius Jupiter | Vision, meaning, exploration, teaching, philosophical scope |
| **Capricorn** | Capricorn Saturn | Mastery, authority, long-term building, professional achievement |
| **Aquarius** | Aquarius Uranus | Innovation, systems thinking, collective benefit, independence |
| **Pisces** | Pisces Neptune | Imagination, intuition, compassion, transcendence, synthesis |

---

### Houses → Life Areas

| House | Technical | Plain Language |
|-------|-----------|----------------|
| **1st** | ASC, chart ruler | Identity, self-expression, personal style, life approach |
| **2nd** | 2nd house, income | Resources, income, values, financial security, assets |
| **3rd** | 3rd house, Mercury | Communication, daily learning, local environment, siblings |
| **4th** | IC, 4th house | Home, family, emotional foundation, roots, private life |
| **5th** | 5th house, Sun | Creativity, pleasure, self-expression, children, joy |
| **6th** | 6th house, routines | Daily work, health, service, routines, habits |
| **7th** | DSC, 7th house | Partnerships, committed relationships, contracts, others |
| **8th** | 8th house, Pluto | Shared resources, intimacy, transformation, depth |
| **9th** | 9th house, Jupiter | Higher learning, travel, philosophy, teaching, meaning |
| **10th** | MC, 10th house | Career, vocation, public role, reputation, visibility |
| **11th** | 11th house, groups | Community, networks, friendships, aspirations, groups |
| **12th** | 12th house, Neptune | Spirituality, unconscious, solitude, hidden work, transcendence |

---

### Aspects → Relationships/Dynamics

| Aspect | Technical | Plain Language |
|--------|-----------|----------------|
| **Conjunction** | Conjunct, 0° | Fusion, merged, unified, inseparable themes |
| **Opposition** | Opposition, 180° | Tension, balance needed, integration challenge, polarity |
| **Trine** | Trine, 120° | Ease, natural flow, gifts, readily available support |
| **Square** | Square, 90° | Friction, dynamic tension, challenge driving action |
| **Sextile** | Sextile, 60° | Opportunity, cooperation available if engaged |

**Never use aspect names in client synthesis**—convert to behavioral descriptions:
- ❌ "Mars square Saturn"
- ✅ "Drive meets structure, creating productive friction when channeled into deadlines"

---

### Dignities → Conditions

| Dignity | Technical | Plain Language |
|---------|-----------|----------------|
| **Domicile** | In domicile, home sign | Natural ease, authentic expression, maximum strength |
| **Exaltation** | Exalted | Enhanced function, honored, elevated expression |
| **Detriment** | In detriment, opposite home | Compensation required, must work harder, not natural |
| **Fall** | In fall | Fundamental challenge, requires remediation, weakest expression |
| **Peregrine** | Peregrine | Neutral, depends on other factors |

**Never use dignity terms in client synthesis**—convert to behavioral descriptions:
- ❌ "Mercury in detriment and fall"
- ✅ "Communication requires structured support systems and compensatory discipline"

---

### Timing Techniques → Time Windows

| Technique | Technical | Plain Language |
|-----------|-----------|----------------|
| **Secondary Progressions** | Progressed Moon, SP Mercury | "Over the next 2-3 years...", "Between now and 2026..." |
| **Solar Return** | SR Ascendant, SR planets | "This year (May 2024-May 2025)..." |
| **Lunar Return** | LR emphasis | "This month...", "During February..." |
| **Transits** | Transiting Saturn, tr. Jupiter | "In the coming months...", "Around mid-2025..." |
| **Eclipses** | Eclipse in 10th | "Major shift period: March-September..." |

**Never use technique names in client synthesis**—convert to date ranges and action focus:
- ❌ "Progressed Mercury enters Cancer"
- ✅ "March 2025-March 2028: Focus shifts to emotional communication and nurturing networks"

---

## Writing Guidelines

### 1. Strengths as Behaviors, Not Traits

**Bad** (trait-based):
- "You're disciplined"
- "You're creative"
- "You're a natural communicator"

**Good** (behavior-based):
- "You build systems that others can follow and trust"
- "You generate original frameworks that synthesize disparate ideas"
- "You translate complex concepts into accessible language through writing and teaching"

**Pattern**: Start with action verb or observable behavior, not abstract trait

---

### 2. Growth as Skill + Nudge Pairs

**Bad** (vague directive):
- "Work on perfectionism"
- "Be more confident"
- "Develop discipline"

**Good** (challenge + trainable skill):
- "Channel perfectionism into constraints: set 300-word caps, use templates, impose shipping gates"
- "Build confidence through evidence: track 50 wins, catalog client testimonials, review past launches"
- "Develop discipline through micro-habits: 5-minute morning reviews, weekly shutdown rituals, monthly audits"

**Pattern**: Name friction + specific practice + concrete constraint

---

### 3. Action Plan Granularity

**Daily** = Micro-habit (< 60 seconds):
- "Note one communication win in phone Notes app"
- "Review today's priority question before any calls"
- "Set timer for focused 90-minute blocks"

**Weekly** = Sustainable practice (< 30 minutes):
- "Publish one 300-word insight on communication patterns"
- "Review week's client interactions, extract one pattern"
- "Map upcoming month's teaching/speaking opportunities"

**Monthly** = Milestone/review ritual:
- "Review quarter's launches, identify 3 patterns"
- "Map next phase's content calendar around nodal themes"
- "Audit systems: what's working, what needs refinement"

**Pattern**: Each level is repeatable, cumulative, and builds on the previous

---

### 4. Timing Translation Rules (if Steps 13-14 included)

**Remove ALL**:
- Planet names (Mercury, Jupiter, Saturn)
- Aspects (conjunction, trine, square)
- House numbers (3rd house, 10th house)
- Degrees (15° Virgo, 7° Pisces)
- Techniques (progressions, returns, transits, SR, LR)
- Traditional terms (retrograde, reception, dispositor)

**Convert to**:
- Date ranges: "March-May 2025", "Over the next 18 months", "Around mid-2026"
- Action focus: "Focus on X", "Build Y", "Channel Z"
- Why it matters: "This period favors...", "Opportunities arise for...", "Natural momentum for..."

**Example Conversion**:
- ❌ "Progressed Mercury square natal Saturn (2025-2026)"
- ✅ "2025-2026: Communication discipline intensifies. Use this friction to build structured teaching systems and refine editorial processes."

---

### 5. One-Line Takeaway Formula

**Structure**:
```
"[Core pattern/strength] + [specific training focus] → [measurable outcome]"
```

**Examples**:
- "Lead with innovative discipline, taking decisive action to serve collective progress while building professional authority"
- "Translate rich insight into structured frameworks through daily publishing rhythm and constraint-driven clarity"
- "Channel precision and service into scalable knowledge products through compensatory systems and community support"
- "Build career visibility through client partnerships, translating depth content into structured communication with community amplification"

**Pattern**: Present-tense verbs, specific (not generic), observable outcome

---

## Quality Checks for Zero Jargon

Before publishing client synthesis, verify:

### Forbidden Terms (Must = 0)
- [ ] Zero planet names (Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto)
- [ ] Zero signs (Aries, Taurus, Gemini... or cardinal/fixed/mutable)
- [ ] Zero houses ("1st house", "10th house", etc.)
- [ ] Zero aspects (conjunction, trine, square, opposition, sextile)
- [ ] Zero techniques (progressions, transits, returns, synastry, composite)
- [ ] Zero traditional terms (ruler, dispositor, decan, domicile, exaltation, retrograde)
- [ ] Zero orb/degree references (2°, 15° Virgo)
- [ ] Zero nodes/angles as terms (North Node, ASC, MC)

### Required Elements
- [ ] Every strength is behavior-based (starts with verb or observable action)
- [ ] Every weakness paired with trainable skill (challenge + nudge)
- [ ] Action plan has Daily/Weekly/Monthly granularity
- [ ] Daily = <60 seconds, Weekly = <30 minutes, Monthly = milestone
- [ ] Timing windows include specific dates AND action focus (not just "good for X")
- [ ] One-line takeaway follows formula (pattern + training → outcome)
- [ ] Could be read by someone with zero astrology knowledge
- [ ] Praxis items concrete enough to add to calendar/checklist

---

## Example: Technical → Client Translation

### Technical Analysis (Step 10)
"Virgo MC ruled by Mercury in Pisces (detriment + fall) in 3rd house. Saturn (decan ruler) also 3rd, both debilitated. Career through communication, but rulers weak—requires compensatory structure. Mars opposition MC (2°) creates drive tension. Jupiter sextile MC (2°) provides community support. North Node 12th mandates depth content."

### Client Synthesis (Translated)
**What This Means for You**
Your career centers on translating complex insights into structured systems through writing, teaching, and content creation. While communication is central, it requires deliberate systems and constraints to channel depth effectively. You thrive when building frameworks that make hidden patterns visible to others.

**Your Strengths**
- You synthesize disparate ideas into coherent frameworks
- You translate abstract concepts into practical applications
- You build systems others can follow and trust
- You identify patterns in complexity that others miss

**Where to Grow**
- **Challenge**: Communication precision under pressure  
  **Practice**: Use templates, word-count caps, and editorial checklists to impose structure

- **Challenge**: Perfectionism delaying launches  
  **Practice**: Set shipping gates (e.g., "300 words by Friday"), use deadlines as creative constraints

**Action Plan**
- **Daily**: Note one communication insight in 30 words or less
- **Weekly**: Publish one 300-word piece on patterns you've identified
- **Monthly**: Review quarter's content, extract 3 recurring themes for next phase

**One-Line Takeaway**
"Channel precision and service into scalable knowledge products through compensatory systems, structured communication, and community amplification."

---

## Placement in Report Structure

**Order**:
1. Technical Analysis (Steps 1-12, all astro language)
2. Quick Worksheet (optional, for astrologer use)
3. **[VISUAL BREAK - horizontal rule]**
4. **Plain Language Summary** (this translation, zero jargon)
5. Technical Source Notes (confidence levels, decision weights—optional)

---

## Back to Parent Skill
After creating zero-jargon client synthesis, place at end of report after technical sections. Ensure all forbidden terms removed and required elements present.
