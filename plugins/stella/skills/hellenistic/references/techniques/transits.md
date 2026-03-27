---
name: transits
description: "Identify when natal aspects repeat as mundane transits (theme-melody moments). Ground interpretation in Stella transit output."
load_pattern:
  required: "normalized Stella natal payload + Stella transit payload + aspect-doctrine.md"
---

# Recurrence Transit Identification

Identify **"theme-melody moments"** when natal planetary aspects repeat in the mundane sky (future transits), creating recurring life themes.

## When to Apply

- "When will this theme return?"
- Recurring patterns or cyclical timing questions
- "Natal aspect repeat" or "pattern returns"
- "Theme melody" or "high power" moments
- "When does this happen again?"

## Core Concept

Recurrence Transit occurs when:
1. **Natal Aspect (A⇔B)** exists between Planet A and Planet B at birth
2. **Mundane Repeat (A'⇔B')** - same two planets form same aspect type in future
3. **Phase Matching** - recurrence ideally matches phase (waxing/waning) of natal aspect
4. **Power Classification**:
   - **High Power**: Recurrence + direct zodiacal contact to natal point
   - **Theme Power**: Recurrence in background (no direct natal contact)—acts as theme-melody

**Key Insight**: Recurrence = **same two planets** + **same aspect type**, regardless of sign.

**Example**: If natal has Jupiter-Saturn conjunction in Scorpio, recurrence is Jupiter-Saturn conjunction in ANY sign (Cancer, Taurus, etc.)—aspect type matters, not sign.

## Required Inputs

- **Birth Data**: Date, time, location (generate natal chart)
- **Target Time Range**: Start and end dates to search (e.g., "next 5 years")
- **Orb Tolerance**: Angular tolerance for aspect detection (typically 5° for major aspects)

## Core Analysis Steps

### Step 1: Extract Natal Aspect Pairs

**Objective**: Identify all major aspects between traditional planets (Sun-Saturn) in natal chart.

**Procedure**:
1. Generate natal chart with `stella chart natal --compact`
2. Calculate zodiacal positions (0-360° ecliptic longitude)
   - **Critical**: Use `abs_pos` for zodiacal longitude, NOT `position` (within-sign 0-30°)
3. Identify major aspects for each planet pair (A-B):
   - Conjunction (0° ±5°)
   - Sextile (60° ±5°)
   - Square (90° ±5°)
   - Trine (120° ±5°)
   - Opposition (180° ±5°)
4. Calculate angular distance: `Δ = |long_A - long_B|`
5. Check aspect type matches
6. Calculate phase relationship (waxing/waning)
7. Store as "Active Themes"

**Output**: List of natal aspects to search for in mundane sky.

### Step 2: Scan Ephemeris for Mundane Repeats

**Objective**: Find exact moments when same two planets form same aspect type in mundane sky.

**Procedure**:
1. Set start/end dates from client
2. Iterate day-by-day through time range
3. Calculate daily planet positions (Swiss Ephemeris)
4. For each natal aspect pair (A-B, Type):
   - Get current mundane positions of A and B
   - Calculate angular difference: `Δ = |long_A_mundane - long_B_mundane|`
   - Check if Δ matches natal aspect type within orb
5. **Critical**: Must match SAME aspect type as natal
   - Example: Natal Mars-Jupiter Trine → only mundane Mars-Jupiter Trines qualify
   - Mundane Mars-Jupiter Conjunctions do NOT qualify (different aspect type)
6. Record date when aspect is tightest (minimum orb) = "peak" recurrence date

**Output**: Chronological list of recurrence events with dates, positions, aspect details.

### Step 3: Calculate Phase Relationship

**Objective**: Determine waxing/waning phase for each mundane recurrence and compare to natal.

**Procedure**:
1. Identify fast and slow planets:
   - Speed order: Moon → Mercury → Venus → Sun → Mars → Jupiter → Saturn
2. Calculate opposition point: `opposition_long = (slow_planet_long + 180°) mod 360`
3. Determine phase:
   - If fast_planet < opposition_long: **Waxing** (moving toward opposition)
   - Else: **Waning** (returning from opposition)
4. Special case: Conjunctions—phase doesn't apply, always "matched"
5. Compare to natal phase:
   - Same phase = **Phase-Matched** (stronger)
   - Different phase = **Phase-Mismatched** (weaker)

**Output**: Phase status (matched/mismatched) for each recurrence.

### Step 4: Classify Recurrence Power

**Objective**: Determine if recurrence has additional natal contact (High Power) or not (Theme Power).

**High Power Recurrence**:
- Mundane repeat occurs WHILE also making direct zodiacal contact to natal point
- Example: Mundane Jupiter-Saturn trine AND Jupiter conjunct natal Mars
- Strongest manifestation—double activation

**Theme Power Recurrence**:
- Mundane repeat in background (no direct natal contact)
- Acts as theme-melody for period
- Ambient activation of natal theme

### Step 5: Interpret Each Recurrence

For each recurrence:
1. Identify natal aspect meaning (what theme repeats?)
2. Note power level (High vs Theme)
3. Check phase matching (stronger if matched)
4. Assess ruler conditions using:
   - `essential-dignities.md`
   - `sect-evaluation.md`
   - `aspect-doctrine.md`
5. Connect to house themes (which life areas activate?)
6. Provide timing window (exact date ±3 days for peak)

### Step 6: Deliver Output

Convert to plain language using `jargon-translator.md`.

## Output Structure

```markdown
## Recurrence Transit Analysis: [Date Range]

### Natal Themes (Active Aspects)
| Aspect | Orb | Phase | Houses | Theme |
|--------|-----|-------|--------|-------|

### Recurrence Timeline

#### [Date]: [Planet A]-[Planet B] [Aspect Type] (High Power | Theme Power)
**Natal Theme**: [Original aspect meaning]
**Phase**: [Matched/Mismatched]
**Power**: [High/Theme with explanation]
**Timing Window**: [Exact date ±3 days]
**What This Means**: [Plain language interpretation]
**Action Guidance**: [Specific practices]

[Repeat for each recurrence]

### Summary Table
| Date | Planets | Aspect | Power | Phase | Key Theme |
|------|---------|--------|-------|-------|-----------|
```

## Bundled Resources

- `scripts/recurrence_scanner.py` — automate ephemeris scanning
- `scripts/phase_calculator.py` — calculate waxing/waning phases

## Quality Checks

- [ ] Aspect detection uses correct zodiacal longitudes (abs_pos, not position)
- [ ] Same aspect type requirement enforced (not just angular proximity)
- [ ] Phase calculated correctly (fast vs slow planet)
- [ ] High Power vs Theme Power classified accurately
- [ ] Timing windows include ±3 day peak periods
- [ ] Plain language conversion applied
- [ ] Chronological ordering preserved

## Core Techniques Referenced

- `essential-dignities.md` — ruler strength
- `sect-evaluation.md` — planetary function
- `aspect-doctrine.md` — aspect interpretation
- `jargon-translator.md` — plain language

## Philosophy

1. **Aspect type is identity** - Same planets + same aspect = recurrence
2. **Sign-agnostic** - Recurrence happens regardless of zodiacal sign
3. **Phase matters** - Matched phase = stronger manifestation
4. **Power levels** - High Power (double activation) > Theme Power (ambient)
5. **Multi-year view** - Scan 5-10 year windows for meaningful patterns
6. **Cyclical themes** - Life themes repeat at predictable intervals
