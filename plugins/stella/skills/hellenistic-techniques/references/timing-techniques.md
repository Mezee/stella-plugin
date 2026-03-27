---
name: "Traditional Timing Techniques"
description: "Secondary Progressions: 1° = 1 year, orb ±1°. Lunar Returns: orb ≤3°, ±3 days. Only load if client explicitly requests timing. Cite: timing-techniques.md:{line}."
---

# Traditional Timing Techniques

## When to Use
Load this skill when client requests forecast, multi-year guidance, or "what's ahead" timing questions. This is **optional**—not every chart analysis requires timing.

**Triggers**:
- "What's ahead for me?"
- "When should I [take action]?"
- "What are the upcoming themes?"
- Client explicitly requests timing
- Steps 13-14 of house delineation (optional)

**Skip if**: Client only needs natal analysis (Steps 1-12 sufficient)

---

## Traditional Timing Hierarchy

Ranked from **most precise to least precise**:

1. **Primary Directions** (zodiacal) — Highest precision, 1° = 1 year
2. **Secondary Progressions** (day-for-year) — Medium-term evolution, 2-3 year themes
3. **Solar Returns** — Annual themes, year-ahead forecast
4. **Lunar Returns** — Monthly windows, 28-30 day cycles
5. **Transits** — Current influences, background context

**For standard delineation**: Focus on Secondary Progressions (Step 13) and Lunar Returns (Step 14) if timing requested. Primary Directions and Solar Returns are advanced techniques covered in separate playbooks.

---

## Secondary Progressions (Step 13)

### Core Concept
**Day-for-year progression**: 1 day after birth = 1 year of life

**Use for**: 2-3 year developmental themes, major life shifts

**Include**: Only if client needs multi-year forecast

---

### Key Events to Track

#### 1. Progressed Planets Changing Signs
**Most significant timing event**—fundamental shift every 20-30 years for personal planets

**Example**: "Progressed Mercury enters Cancer in March 2025—communication style shifts toward nurturing, emotional intelligence, and relational depth over next 30 years."

**Interpretation**:
- Note exact month/year of sign change
- Describe shift in planetary function (new sign qualities)
- Frame as long-term evolution (not temporary)
- Convert to plain language for client synthesis

---

#### 2. Progressed Planets Changing Houses
**New life area emphasis** when progressed planet enters new natal house

**Example**: "Progressed Moon enters 10th house (2024-2026)—career and public visibility emphasized for 2.5 years."

**Interpretation**:
- Note house ingress date
- Describe new life area emphasis
- Duration depends on planet speed (Moon = 2.5 years/house, Sun = ~30 years/house)

---

#### 3. Progressed Aspects to Natal Planets
**2-3 year activation windows** for specific themes

**Orb Standards**:
- Conjunctions/oppositions: ±1° (3-year window)
- Squares/trines: ±0.5° (2-year window)

**Example**: "Progressed Mercury square natal Saturn (2024-2026)—communication discipline intensifies. Use friction to build structured teaching systems and refine editorial processes."

**Interpretation**:
- Calculate exact year of perfection (0° orb)
- Note 1-2 years on either side of exact
- Describe challenge/opportunity
- Provide action guidance

---

#### 4. Progressed Moon Cycle
**2.5-year cycle through each natal house**—monthly themes within

**Example**: "Progressed Moon in 10th (2024-2026)—career/reputation emphasis. Monthly lunar returns in this period favor professional launches, visibility work, and reputation building."

**Interpretation**:
- Note current progressed Moon house
- Describe 2.5-year emphasis
- Connect to monthly lunar returns (Step 14)

---

### Calculating Secondary Progressions

**Method**:
1. Use MCP tool: `mcp_astrovisor_calculate_secondary_progressions`
2. Required parameters: birth data + target date (progression_date)
3. Extract progressed planet positions
4. Compare to natal chart for sign changes, house ingresses, aspects

**Example MCP Call**:
```yaml
name: "Avery Example"
datetime: "1990-05-15T14:30:00"
latitude: 40.7128
longitude: -74.006
location: "New York, USA"
timezone: "America/New_York"
progression_date: "2025-01-01"  # Current year or target year
```

---

### Plain Language Conversion (for Client Synthesis)

**Technical**:
"Progressed Mercury enters Cancer March 2025, progressed Moon in 10th house 2024-2026, progressed Mercury square natal Saturn 2025 exact"

**Client Synthesis**:
"March 2025-March 2028: Communication style evolves toward emotional intelligence and relational depth. 2024-2026: Professional visibility and career emphasis peaks—ideal window for launches, reputation building, and public-facing work. 2025-2026: Communication discipline intensifies—channel this friction into structured teaching systems and editorial refinement."

---

## Lunar Returns (Step 14)

### Core Concept
**Monthly chart cast** when Moon returns to natal position (every 28-30 days)

**Use for**: Month-by-month timing, specific action dates, opportunity windows

**Include**: Only if client needs monthly specificity (less common for general delineation)

---

### Key Factors to Interpret

#### 1. Lunar Return Ascendant Sign/House
**Month's identity and action focus**

**Example**: "Lunar Return ASC in Leo (1st house)—February emphasizes confident self-expression, visibility, and leadership presence."

**Interpretation**:
- Note LR ASC sign and natal house placement
- Describe monthly identity/action style
- Frame as 28-30 day window

---

#### 2. LR Planets in Angular Houses
**Active life areas** for that month

**Example**: "LR Mercury in 10th house—February favors career communication, professional writing, teaching opportunities."

**Interpretation**:
- Note which LR planets fall in natal 1st/4th/7th/10th
- Describe emphasized life areas
- Provide specific action guidance

---

#### 3. LR Aspects to Natal Significators
**Timing triggers** for house themes

**Orb Standards**: ≤3° (window narrows to ±3 days around LR date)

**Example**: "LR Venus trine natal MC (1°)—February 15-20: Partnership and career synergy peak. Schedule client meetings, collaborative launches, or relationship-building events."

**Interpretation**:
- Calculate LR-to-natal aspects
- Narrow timing to ±3 days around LR date
- Provide specific action window

---

### Calculating Lunar Returns

**Method**:
1. Use MCP tool: `mcp_astrovisor_calculate_lunar_return`
2. Required parameters: birth data + target month (return_date)
3. Extract LR ASC, LR planet positions, LR-to-natal aspects
4. Interpret for 28-30 day window

**Example MCP Call**:
```yaml
name: "Avery Example"
datetime: "1990-05-15T14:30:00"
latitude: 40.7128
longitude: -74.006
location: "New York, USA"
timezone: "America/New_York"
return_date: "2025-02-01"  # Target month
```

---

### Plain Language Conversion (for Client Synthesis)

**Technical**:
"LR ASC Leo 1st, LR Mercury 10th, LR Venus trine natal MC 1° (Feb 15-20)"

**Client Synthesis**:
"February 2025: Lead with confident visibility and self-expression. Professional communication and teaching opportunities peak mid-month. February 15-20: Partnership and career synergy—schedule client meetings, collaborative launches, or relationship-building events."

---

## When to Include Timing (Decision Matrix)

### Include Secondary Progressions (Step 13) IF:
- [ ] Client explicitly requests multi-year forecast
- [ ] Progressed planet changing signs within 2 years
- [ ] Progressed planet entering new house within 2 years
- [ ] Tight progressed-to-natal aspects forming (≤1° orb)
- [ ] Major life transition (career change, relocation, partnership)

### Include Lunar Returns (Step 14) IF:
- [ ] Client needs monthly action specificity
- [ ] Time-sensitive decision (launch, move, relationship milestone)
- [ ] Already including progressions (Step 13) and client wants granularity
- [ ] Current month has significant LR-to-natal contacts

### Skip Timing IF:
- [ ] Client only needs natal understanding (Steps 1-12)
- [ ] No explicit request for forecast
- [ ] Natal analysis sufficient for question
- [ ] No significant progressions/returns in near term

**Default**: Natal analysis (Steps 1-12) is complete without timing. Add timing only when client needs it.

---

## Transits (Background Context)

### When to Mention
**Rare**—only if major outer planet transit to significator within 1 year

**Orb Standards**: ≤3° to angles/rulers

**Example**: "Transiting Saturn enters 10th house March 2025—2.5 year career restructuring cycle begins."

**Interpretation**:
- Note outer planet (Saturn, Uranus, Neptune, Pluto) only
- Describe long-term cycle (not month-by-month)
- Frame as background context, not primary timing

**Generally skip**: Transits are too common and ephemeral for standard delineation. Focus on progressions/returns for personalized timing.

---

## Plain Language Timing Conversion Guidelines

### Remove ALL Astrological Terms
**Forbidden** in client synthesis:
- Planet names (Mercury, Jupiter, Saturn, progressed planets)
- Aspects (conjunction, trine, square)
- House numbers (3rd house, 10th house)
- Degrees (15° Virgo, 1° orb)
- Techniques (progressions, returns, transits, SR, LR)
- Traditional terms (retrograde, reception, dispositor)

---

### Convert to Date Ranges + Action Focus

**Pattern**:
```
[Date range]: [What to focus on—plain language] + [Why it matters] + [Specific action]
```

**Examples**:

**Progression**:
- ❌ "Progressed Mercury enters Cancer March 2025"
- ✅ "March 2025-2028: Communication evolves toward emotional intelligence and relational depth. Focus on nurturing client relationships and intuitive teaching methods."

**Lunar Return**:
- ❌ "LR Mercury in 10th, LR Venus trine MC (Feb 15-20)"
- ✅ "February 2025: Professional communication peaks. Mid-month (15-20): Partnership and career synergy—schedule client meetings and collaborative launches."

**Aspect Formation**:
- ❌ "Progressed Mercury square natal Saturn 2025-2026"
- ✅ "2025-2026: Communication discipline intensifies. Channel friction into structured teaching systems, editorial refinement, and constraint-driven clarity practices."

---

## MCP Tool Integration

### Required Tools

**For Secondary Progressions (Step 13)**:
- Tool: `mcp_astrovisor_calculate_secondary_progressions`
- Parameters: birth data + progression_date (target year)

**For Lunar Returns (Step 14)**:
- Tool: `mcp_astrovisor_calculate_lunar_return`
- Parameters: birth data + return_date (target month)

### Data Extraction Patterns

**From Secondary Progressions Response**:
- Extract `progressed_planets` array (positions by sign/house)
- Note `progressed_aspects` with orbs ≤1°
- Identify sign changes for personal planets
- Map house ingresses

**From Lunar Return Response**:
- Extract `lunar_return_ascendant` (sign and house)
- Note `lunar_return_planets` in angular houses (1/4/7/10)
- Extract `lunar_return_aspects` to natal significators (≤3°)
- Calculate ±3 day windows around LR date

---

## Synthesis Structure with Timing

**If including Steps 13-14**, structure report as:

```markdown
## [TECHNICAL ANALYSIS: Steps 1-12]
[All natal analysis, highest-weight factors, anchor synthesis]

## Solar Progression Timeline (Step 13)
[Progressed sign changes, house ingresses, aspects—2-3 year themes]

## Lunar Timing Windows (Step 14)
[Monthly LR emphasis, specific action dates—28-30 day cycles]

---

## [PLAIN LANGUAGE SUMMARY]
### What This Means for You
[Synthesis in plain language]

### Timing Highlights
- [Date range]: [Action focus—no astro terms]
- [Date range]: [Action focus—no astro terms]
- [2-4 bullets maximum]
```

**Timing Highlights** section uses converted language from Steps 13-14, not technical language.

---

## Quality Checks for Timing Integration

Before publishing timing sections, verify:

### Technical Accuracy
- [ ] MCP tools called with correct birth data
- [ ] Progression dates calculated correctly (day-for-year)
- [ ] Lunar return dates within target month
- [ ] Orb standards applied (progressions ±1°, LR ±3°)
- [ ] Sign changes/house ingresses noted with exact dates

### Plain Language Conversion
- [ ] All timing converted to date ranges (no "progressed Mercury")
- [ ] Action focus included (not just "good period for X")
- [ ] Specific behaviors/practices recommended
- [ ] Zero astrological jargon in client synthesis
- [ ] Timing Highlights section has 2-4 bullets maximum
- [ ] Each bullet: date range + action focus + why it matters

---

## Example: Complete Timing Integration

### Step 13: Secondary Progressions (Technical)
**Progressed Mercury**: Pisces 10° (natal), enters Aries March 2027  
**Progressed Moon**: Capricorn 10th house (2024-2026)  
**Progressed Aspects**: Progressed Mercury square natal Saturn (0°34' applying, exact 2025)

---

### Step 14: Lunar Returns (Technical)
**February 2025 LR**: ASC Leo (1st house), Mercury in 10th, Venus trine natal MC (1°15')  
**March 2025 LR**: ASC Virgo (1st house), Saturn in 10th, Mars square natal MC (2°)

---

### Plain Language Summary: Timing Highlights
- **2025-2026**: Communication discipline intensifies—channel friction into structured teaching systems, editorial refinement, and constraint-driven clarity practices
- **2024-2026**: Professional visibility and career emphasis peaks—ideal window for launches, reputation building, and public-facing work
- **February 15-20, 2025**: Partnership and career synergy—schedule client meetings, collaborative launches, relationship-building events
- **March 2027+**: Communication style shifts toward directness and action-orientation—begin testing faster publishing rhythms and decisive messaging

---

## Back to Parent Skill
After completing timing analysis (Steps 13-14), integrate findings into Plain Language Summary (Timing Highlights section). Ensure all technical terms converted to date ranges + action focus.
