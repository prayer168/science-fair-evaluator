# Example: Phase 1 in English

**User:** My 4th grader noticed that an ice cube melts faster on a metal tray than on a plastic plate. Is that a good science fair project?

> Language: English (from the user's message). Region: not stated; the user did not name a fair, so the agent states its assumption and searches international sources plus general student-project archives.

---

## Evidence ledger

| Item | Status | Notes |
|---|---|---|
| Material the user provided | Verified | One observation, no data yet |
| Regional prior work | Unsure | No region given; assumed international. Tell me your country or fair and I will search its archive too |
| International prior work | Found | Several university demos and one classroom handout compare metal and plastic |
| Safety limits | Known | Room temperature, no heat source, no sharp tools |
| Main assumptions | Stated | Grade 4, about 6–8 weeks, household materials |

## Seed diagnosis and prior work

The observation is real heat conduction: a metal tray carries heat from the room into the ice faster than plastic. As a raw seed it is a **known demonstration** ("which plate melts ice faster"), so it is not yet an investigation. The mechanism, measurable outcome (time to melt, or meltwater mass over time) and controls are all within reach of a 9-year-old.

| Source and year | What was tested | Method and measurement | Main finding | Overlap with this seed | What is still open | Source quality |
|---|---|---|---|---|---|---|
| UC Santa Barbara Physics, "52.10 — Amazing Ice Melting Blocks" (lecture demo, undated) [1] | Aluminium plate vs plastic-foam plate, same colour and size | Watch which ice cube melts first; feel each plate | Ice on aluminium melts much faster; aluminium feels colder | High | No numbers, no repeats, one thickness | University demo (A) |
| UC Santa Cruz Physics Demonstration Room, "Ice Melting Blocks" (undated) [2] | Aluminium vs plastic-foam block | Infrared thermometer shows both start at 17.5 °C; students predict, then watch | Gives k ≈ 205 W/m·K (aluminium) vs 0.03 W/m·K (foam) | High | Thickness and heat stored in the block not tested | University demo (A) |
| Purdue Physics & Astronomy, "Demos: 3B-05 Ice Melting Blocks" (undated) [3] | Aluminium vs plastic block | Visual comparison | Ice on aluminium melts faster; page cites both conductivity and heat capacity | High | Heat capacity named but not separated from conductivity | University demo (A) |
| Kids' Quest "Investigators on the Job", "Ice Melt" student handout (undated, NSF-supported SciGirls) [4] | Metal, plastic and wood samples | Observations at 1, 3, 5 … 15 min; no numeric melt measure | Compares heat conduction with electrical conduction | High | No meltwater mass, no controlled thickness | Educational (B) |

Searched 2026-12-24, English only; no country given, so no regional fair archive was searched.

Union of what is already known: metal melts ice faster than plastic, metal feels colder, and the cause is thermal conductivity. The demos also ask students to feel and predict. None of them measures meltwater, repeats trials or changes thickness.

Overlap: **O3** for the raw "which material is fastest" version. Novelty gate: **N2, redesign required**. Do-not-repeat: ranking plate materials by melt time; "feel it, then watch it melt" as a one-off demo.

## Candidate comparison

| Candidate | Question and evidence | New gap | Researchability | Mechanism | Novelty | Age suitability | Ownership | Measurability | Control | Safety | Cost | Real-world value | Presentation | Biggest risk |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A | Does plate **thickness** change melt speed for the same metal? Meltwater mass every 2 min | Thickness as heat store, rarely tested at child scale | 5 | 4 | 3 | 5 | 5 | 4 | 4 | 5 | 4 | 3 | 4 | Getting plates of equal area |
| B | Can a student **predict** melt time from how cold a surface feels? Rating vs melt time | Links touch sensation to measured conduction | 4 | 4 | 4 | 4 | 5 | 3 | 3 | 5 | 5 | 3 | 5 | Touch ratings are subjective |
| C | Which **cover** keeps ice frozen longest on a metal tray? Melt time with 4 covers | Insulation vs conduction on the same tray | 4 | 3 | 2 | 5 | 4 | 4 | 4 | 5 | 5 | 4 | 3 | Very common topic |

## Candidate cards

### Candidate A | Does a thicker metal plate melt ice faster or slower?

- Core question: For aluminium plates of the same area, how does thickness change the meltwater produced in 20 minutes?
- Evidence to measure: meltwater mass (g) every 2 minutes, 5 repeats per thickness
- Contribution type / gap: mechanism (heat stored in the plate vs heat flowing from the room)
- Overlap level and novelty gate: O1 / N0
- Hard gates: Pass
- Estimated weeks: 6; key equipment: kitchen scale (0.1 g), 3 plate thicknesses, ice mould; biggest risk: equal-area plates; fallback: stack thin plates.

### Candidate B | Can "feels colder" predict "melts faster"?

- Overlap level and novelty gate: O2 / N1. The demos [1] [2] already ask students to feel and guess, so the new part must be a blind, scored rating tested against measured melt rates, written into the title and purposes.
- Hard gates: Conditional pass, because touch ratings need a blind rating rule.

### Candidate C | Which cover keeps ice frozen longest?

- Overlap level and novelty gate: O3 / N2. Shown so you can see why it is not recommended.

Sources (checked 2026-12-24):
1. https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/52.10.html
2. https://ucscphysicsdemo.sites.ucsc.edu/?p=4978
3. https://www.physics.purdue.edu/demos/display_page.php?item=3B-05
4. https://sdpb.sd.gov/KQInvestigator/documents/Ice%20Melt%20Student.pdf

## Recommendation and choice

I recommend **A**: it turns a known demo into a "why" question your student can measure with a kitchen scale.

Reply "Choose A", "Choose B" and so on, or paste the title you want turned into the full research plan.
