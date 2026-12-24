# Changelog

## 2.1.0 - 2026-12-24

- Added quick triage: one-line seeds get a short, phone-friendly answer (verdict, what is already done, three directions, recommendation) while still running both search lanes and every gate. "Full version" switches to the complete evaluation.
- Replaced the placeholder prior-work rows in the Phase-1 examples with real sources checked on 2026-12-24 (Taipei and Pingtung science fair projects, UC Santa Barbara, UC Santa Cruz and Purdue physics demos, Kids' Quest, HugKum, School Compass), with links.
- Added quick-triage examples in Traditional Chinese, English and Japanese, and a quick-triage section in the quality checklist.

## 2.0.0 - 2026-12-22

- Multilingual output: answers follow the user's language, with built-in Traditional Chinese (Taiwan), English and Japanese headings, labels and fixed sentences in the new `references/localization.md`.
- Region-aware prior-work search: the regional lane now follows the user's country or named competition (Taiwan, Japan, English-speaking fairs) instead of always Taiwan, plus the international lane in every run.
- Templates rewritten as language-neutral section IDs (P1–P5, S0–S18, SV) with English instructions; Taiwan 作品說明書 conventions kept as the `zh-Hant` default.
- Added `examples/` with worked Phase-1 walkthroughs in three languages and a Phase-2 excerpt; example prior-work rows are placeholders so no citation is invented.
- Added a middle-school (lower-secondary) grade band with its own method and analysis ceiling; safety and student-ownership gates unchanged.
- Added a one-page student topic card (`references/student-card-template.md`), offered after every Phase-2 plan.
- Added Phase-2 examples in Traditional Chinese and Japanese, student-card examples, and a buyer README in three languages.
- Licensed under CC BY-NC 4.0 (`LICENSE`); the licence file stays out of the Agensi zip, whose copy follows Agensi's buyer terms.
- Added Agensi packaging: `agensi/` (buyer README, listing draft, listing frontmatter, licence options) and `tools/build-agensi-zip.py`, which builds the upload zip and blocks off-platform links (Agensi Terms 6.3a).

## 1.3.1 - 2026-11-16

- 整合本機的資料查核、風險人工複核與研究計畫交付檢查，保留 v1.3.0 的新穎性與重疊度流程。

## 1.3.0 - 2026-09-25

- Added a mandatory novelty/overlap gate before candidate scoring and again before full prework drafting.
- Added `references/novelty-overlap-gate.md` with Taiwan + international search requirements, O0–O4 overlap levels, N0–N3 novelty decisions, research-gap tests, calibrated novelty language, and do-not-repeat rules.
- Required a prior-work matrix that synthesizes the union of what is already known rather than comparing sources in isolation.
- Prohibited treating AI, Arduino/ESP32, sensors, dashboards, heatmaps, 3D printing, or extra repetitions as novelty by themselves.
- Added explicit G0–G3 stage gates: prior-work/novelty, research alignment, apparatus/logistics, and pilot readiness.
- Expanded the complete prework template with search boundaries, overlap matrix, do-not-repeat list, engineering trade-offs, robustness/stability testing, external validation, and an 18-field research architecture.
- Strengthened the final quality checklist to reject or redesign high-overlap directions before formal experiments.

## 1.2.0 - 2026-08-02

- Replaced the four-mode workflow with a mandatory two-phase workflow: automatic evaluation and candidate selection, followed by a complete prework book after selection.
- Required every new seed to trigger domestic and international prior-work search, novelty and feasibility assessment, and 3–5 distinct candidate directions.
- Added a reusable candidate-selection template with hard-gate status, scores, risks, resources, and selection handoff.
- Updated the prework template so that the completed work excludes Discussion and Conclusion sections.
- Updated the UI prompt and skill description to reflect the selection-first workflow.

## 1.1.0 - 2026-08-02

- Rewrote `README.md` as a complete guide to the Skill's purpose, audience, inputs, features, operating modes, installation, updating, invocation, prompt examples, file structure, maintenance, and versioning.
- Added `version.md` as the detailed human-readable iteration history.
- Completed an end-to-end workflow test covering topic search, prior-work comparison, stage gates, scoring, research evolution, experiment design, data analysis, prototype iteration, real-world validation, and quality review.
- Confirmed that AI, Arduino, ESP32, Python, sensors, computer vision, and IoT are used only when they improve evidence quality.
- Synchronized version references across `VERSION`, `SKILL.md`, `README.md`, `CHANGELOG.md`, and `version.md`.

## 1.0.0 - 2026-08-02

- Rebuilt the Skill around the inquiry chain: real problem → scientific mechanism → measurable method → experiment or prototype → data analysis → real-world validation.
- Added four operating modes: rapid triage, full evaluation, complete prework report, and research evolution.
- Added evidence intake, prior-work comparison, candidate generation, stage gates, scoring, research definition, experiment architecture, validation, logistics, and final quality review.
- Added hard safety, testability, student-ownership, resource, data-quality, novelty, and completion gates.
- Added the Research Evolution Engine for upgrading common, descriptive, repetitive, or technology-decorated topics.
- Added a quality-validation checklist that verifies title–purpose–experiment–measurement–analysis alignment.
- Removed the rigid requirement to manufacture 2–3 experiments for every purpose; experiment count must now be scientifically justified.
- Strengthened citation integrity, uncertainty labeling, calibrated novelty claims, and anti-fabrication requirements.
- Clarified appropriate use of AI, Python, Arduino, ESP32, sensors, computer vision, and IoT as measurement tools rather than novelty decorations.

## 0.6.0 - 2026-08-02

- Required the final bibliography heading to be `參考文獻`.
- Prohibited using `參考來源`, `參考資料`, `來源`, or plain link lists as the final reference section.
- Clarified that every reference entry must be formatted in APA style, with links included inside the APA entry when available.

## 0.5.0 - 2026-08-02

- Added a required topic-formulation phase before report writing.
- Required domestic and international searches for similar experiments before choosing the formal title.
- Required a comparison of prior work, novelty, feasibility, safety, data quality, and award potential.
- Required the skill to recommend one best topic and develop the report around that topic only.
- Clarified that every child experiment must include detailed procedures and record tables.

## 0.4.0 - 2026-08-02

- Required research methods to map to research purposes.
- Expanded acquisition, safety, risk-control, and reference guidance.

## 0.3.0 - 2026-08-02

- Added Taiwan science fair report conventions, literature-based motivation, and APA references.

## 0.2.0 - 2026-08-02

- Added the complete prework-report template and local version tracking.

## 0.1.0 - 2026-08-02

- Initial science fair evaluation skill.
