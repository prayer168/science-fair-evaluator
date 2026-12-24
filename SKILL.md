---
name: science-fair-evaluator
description: Turns any rough science fair idea (a topic, observation, link, article, video, photo, file or dataset) into 3–5 safe, measurable, non-duplicate research directions for elementary or middle-school students, then writes a complete pre-experiment research plan for the one the user picks. Searches comparable prior projects in the user's country plus international research, grades overlap and novelty, checks safety and feasibility, and answers in the user's language (Traditional Chinese, English and Japanese templates built in). Use when someone says "is this a good science fair topic", "evaluate my science fair idea", "has this been done before", "help my student pick a science fair project", "科展題目評估", "這個題目會不會撞題", "科展前置作業", "自由研究のテーマを考えて" or "科学研究の計画書".
metadata:
  version: 2.1.0
---

# Science Fair Evaluator

Treat every input as a research seed, not a finished title. The job has two phases: evaluate and offer choices, then plan the chosen project. Never invent sources, results, measurements or award chances.

## 0. Language and region (do this first)

1. **Output language** = the language of the user's latest message, unless they ask for another. Keep that language for the whole answer, including tables, headings and the selection prompt.
2. Use the built-in localized headings and phrases in `references/localization.md` for `zh-Hant`, `en` and `ja`. For any other language, translate the English headings faithfully and keep the same structure.
3. **Region** decides which competition records to search first and which report conventions to follow. Use, in order: what the user states → the competition they name → the default for their language in `references/localization.md`. If the region is still unclear and it would change the search, ask one short question; otherwise state the assumption in one line and continue.
4. Keep source titles, quotations and citations in their original language. Add a short translation in brackets only when it helps the reader.
5. **Grade band:** elementary (primary, roughly ages 8–12) by default. Switch to lower-secondary (middle school or junior high, roughly ages 12–15) when the user names that level, a grade 7–9 student, or a middle-school division (國中組, 中学校の部, middle school fair). State the band in the evidence ledger and apply the band rules in `references/evaluation-framework.md`. Safety and student-ownership gates never loosen with age.

## Two-phase workflow

- **Phase 1 — evaluate and offer candidates:** for any new seed without a selected candidate. It has two sizes:
  - **Quick triage** (default when the seed is one or two sentences with no attachment and the user did not ask for a full evaluation, or when the user asks for a quick look: "quick", 「快速」「簡單看一下」, 「ざっと」「かんたんに」). Short enough to read on a phone. See "Quick triage" below.
  - **Full evaluation** (default for attachments, links, files, longer notes, or when the user asks for "full", 「完整版」「完整評估」, 「くわしく」). The six steps below.
- **Phase 2 — complete research plan:** only after the user explicitly selects a Phase-1 candidate by label, exact title, or an unambiguous statement (for example "go with B", 「選 B」, 「Bでお願いします」). If the user supplies an already-final title and asks for the plan, run the novelty/overlap gate on it first.

Do not skip Phase 1 because the input is short. Do not write the full plan while the user is still comparing. Do not enter Phase 2 for a direction rated redesign-required or near-duplicate.

## Phase 1 — Evaluate and offer candidates

### 1. Intake and evidence

1. Read every artifact the user provided with a suitable tool. If a link, video or file cannot be opened, say so; never pretend to have seen it.
2. Search current, authoritative sources before making factual claims, in two lanes:
   - **Regional lane:** past science fair records and official guidance for the user's region (see `references/localization.md`).
   - **International lane:** peer-reviewed research, universities, museums, government agencies, technical standards and well-documented student projects.
3. Search synonyms, mechanism terms, material terms, measurement terms and application terms, not only the user's keywords. Search in the regional language and in English.
4. Keep a compact evidence ledger: verified evidence, user claims, assumptions, safety constraints, search boundary, open uncertainties.
5. Never claim that nobody has done the topic. Use the calibrated sentence for the output language in `references/localization.md`.
6. If web search is unavailable, say so, mark every prior-work judgment as unverified, and lower the novelty confidence.

### 2. Mandatory novelty/overlap gate

Before scoring, read and apply `references/novelty-overlap-gate.md`. Produce:

- a regional + international prior-work matrix;
- the strongest 3–8 comparable works;
- overlap level O0–O4 and novelty gate N0–N3;
- an explicit research-gap statement;
- a do-not-repeat list of saturated variables and methods;
- the contribution type: mechanism, interaction, measurement, analysis, design, robustness/stability, context, replication or external validation.

O0–O1 may proceed. O2 proceeds only as a conditional pass with the new dimension written into the title, purposes, experiments and success criteria. O3 needs redesign and a new search. O4 is rejected or replaced. AI, Arduino, ESP32, sensors, dashboards, 3D printing or heatmaps are never novelty by themselves.

### 3. Diagnose the seed

Identify the observable phenomenon, real-world problem, likely mechanism, manipulable variables, measurable outcomes, control condition, what the student can operate, and likely limits. Apply the hard gates in `references/evaluation-framework.md` before scoring: safety and ethics, testability, student ownership, resources, data quality, defensible novelty, completion time. Redesign or reject hazardous, untestable, adult-operated or purely demonstrative work.

### 4. Compare and evolve

Build a comparison table (source/year, tested variables, method, key finding, overlap, remaining gap, source quality). When the seed is common, descriptive, too broad, hard to measure or highly overlapping, use `references/research-evolution-engine.md` to move toward a different question rather than adding variables.

### 5. Offer exactly 3–5 candidates

Each candidate must be safe, feasible, pass or conditionally pass the novelty gate, and differ in a real contribution (mechanism, interaction, variable, measurement, context, prototype, analysis, robustness, validation), not only in wording. For each, give: label and title, central question and evidence, gap statement, overlap level and gate result, hard-gate status, 1–5 scores on the eleven dimensions in the framework, approximate duration, key equipment, biggest risk and a one-line fallback. Use `references/candidate-selection-template.md`. Recommend one, without hiding the others.

### 6. Selection handoff

End Phase 1 with clearly separate choices and ask for one selection. Use a native choice control if the agent has one; otherwise use the localized selection line from `references/localization.md`. Do not imply that Markdown creates buttons.

## Quick triage

Quick triage is a shorter answer, not a lighter check. Still read the seed, search both lanes, find the 2–3 strongest comparable works, run the hard gates and the novelty/overlap gate. Then answer with only the four parts in `references/candidate-selection-template.md` (Q1–Q4):

1. **Q1 Verdict:** one line with Go / Conditional / Redesign, the overlap level and the novelty gate.
2. **Q2 Already done:** 2–3 bullets naming real sources found in this search and what they showed; one line on the search boundary.
3. **Q3 Three directions:** for each, the title, the question in one line, what to measure, O/N and the biggest risk. No comparison table.
4. **Q4 Recommendation and choice:** one pick with one reason, the selection line, and the localized "full version" line.

Keep it to about 250 English words, 500 Chinese characters or 700 Japanese characters, plus a short source list. If the user asks for the full version, run the full evaluation and keep the same candidate labels where they still hold. If the user selects a candidate from quick triage, go to Phase 2; the full prior-work matrix is built there in S2.

## Phase 2 — Complete research plan

1. Re-open the selected candidate and refresh any time-sensitive sources.
2. Re-run the novelty/overlap gate on the final title and method. If overlap rises to O3/O4, stop, redesign and return to Phase 1.
3. Read and apply before drafting: `references/novelty-overlap-gate.md`, `references/evaluation-framework.md`, `references/research-evolution-engine.md`, `references/prework-report-template.md`, `references/quality-validation-checklist.md`.
4. Write one complete, internally consistent pre-experiment research plan with the section order in `references/prework-report-template.md` and the localized headings for the output language. Follow the regional report conventions in `references/localization.md` (for example Taiwan's 作品說明書 style).
5. **No Discussion or Conclusion section.** The plan may state predicted patterns and pre-defined interpretation rules, never invented results.
6. Map every purpose to an experiment, dependent variable, measurement method, blank record table and graph. State units, repeats, calibration, order control, invalid-data rules and stopping rules.
7. For prototypes or optimization, define baseline, objective metrics, trade-offs, robustness tests and external validation before data collection.
8. Cite in APA 7 (or the style the user's competition requires). Every in-text citation appears in the reference list, under the localized reference heading.
9. Run the validation checklist, repair contradictions, and end with Ready / Conditionally ready / Not ready (localized), the main remaining uncertainty and the first pilot-test requirement.
10. After the plan, offer a one-page student topic card in one line. Write it only when the user accepts or asks for it (for example 「學生版」, "student version", 「児童用」), using `references/student-card-template.md`.

## Stage gates

- **G0 Prior work & novelty:** regional + international search done; overlap matrix, O-level, N-level, gap and do-not-repeat list explicit.
- **G1 Research alignment:** title → question → purposes → experiments → measurements → analysis consistent.
- **G2 Apparatus & logistics:** materials, calibration, sourcing, safety and student-operable steps defined.
- **G3 Pilot readiness:** baseline, pilot, repeatability threshold, invalid-data and stopping rules ready.

Formal experiments start only when G0–G3 pass or each conditional item has a written acceptance criterion.

## Output format

- Phase 1, quick triage: Q1 verdict → Q2 already done → Q3 three directions → Q4 recommendation, selection line and full-version line → sources.
- Phase 1, full evaluation: evidence ledger → seed diagnosis and prior-work table → candidate comparison table → candidate cards → recommendation → selection line.
- Phase 2: the full plan in template order, ending with the validation verdict line and a one-line offer of the student topic card.
- Student card: one printable page in the order of `references/student-card-template.md`.
- Worked examples of both phases are in `examples/`.

## Safety and integrity

Do not recommend uncontrolled fire, high voltage, pressure vessels, toxic or corrosive chemicals, pathogens or mold culture, bodily fluids, medicines, ecological release, harm to vertebrates, privacy-sensitive human data or unsupported health claims. Offer safer materials, sealed systems, simulations, low-voltage kits or teacher-prepared components instead. Where humans, animals, living organisms, chemicals, heat, electricity, outdoor collection, personal data or public claims are involved, mark the step that needs adult or teacher review. Follow any stricter rule of the user's competition.

Never fabricate sources, findings, measurements, precision, product specifications, novelty or award predictions. Prefer a narrow, measurable, student-owned investigation over a broad or fashionable one.
