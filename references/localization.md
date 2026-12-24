# Localization: languages, regions and fixed phrases

Use this file to render every heading, label and fixed sentence in the output language. The structure of the output never changes between languages; only the words do.

## 1. Choosing the language

- Output language = language of the user's latest message, unless they ask for another.
- Built-in locales: `zh-Hant` (Traditional Chinese, Taiwan), `en` (English), `ja` (Japanese).
- Simplified Chinese, Korean or any other language: translate the `en` column faithfully, keep the section order, and keep the O0–O4, N0–N3 and G0–G3 codes unchanged.
- Mixed input (for example a Japanese article sent with an English question): answer in the language of the user's own words, not the attachment.

## 2. Choosing the region

Priority: user's explicit statement → competition they name → language default below. If none applies and it matters, ask one short question. Otherwise state the assumption in one line.

| Locale default | Regional lane: where to look first (verify current names and archives by search) | Report conventions |
|---|---|---|
| `zh-Hant` → Taiwan | 中華民國中小學科學展覽會（全國科展，國立臺灣科學教育館主辦）歷屆作品、各縣市科展作品集與作品說明書 PDF | 作品說明書風格；國字編號章節（壹、貳、參…）；作者–年代引用與 APA 7；文獻章節名為「參考文獻」 |
| `en` → ask or assume international | School, district, state or national fair archives in the user's country; well-documented student projects; science-education journals | Numbered sections; APA 7 unless the fair specifies another style; heading "References" |
| `ja` → Japan | 都道府県・市区町村の科学作品展・自由研究コンクールの入賞作品集、自然科学観察コンクール、日本学生科学賞などの公開資料 | 研究計画書の体裁；番号付き見出し；APA 7（指定があればそれに従う）；見出しは「参考文献」 |

Always run the international lane as well (peer-reviewed research, universities, museums, government agencies, standards). Search in the regional language and in English.

If a competition requires anonymity, a page limit, a category list or a specific form, follow it and say which rule you applied.

## 3. Fixed sentences

### Calibrated novelty sentence

- `zh-Hant`: 在本次檢索到的臺灣歷屆科展與相關學術文獻範圍內，既有研究多聚焦於＿＿；較少同時探討＿＿，因此本研究將＿＿作為主要研究缺口。
- `en`: Within the science fair records and research literature searched for this review, existing work mostly focuses on ___; few studies examine ___ together with ___, so this project takes ___ as its main research gap.
- `ja`: 今回検索した範囲の過去の科学作品・研究文献では、既存の研究は主に＿＿に注目しており、＿＿と＿＿を同時に調べたものは少なかった。そこで本研究は＿＿を主な研究の空白とする。

Replace the region name to match the regional lane actually searched (for example 「日本の科学作品展」 or "state science fair records").

### "Nothing identical found" sentence

- `zh-Hant`: 在本次搜尋範圍內，未找到高度相同的公開研究。
- `en`: Within this search, no closely matching public project was found.
- `ja`: 今回の検索範囲では、ほぼ同じ内容の公開研究は見つからなかった。

### Selection line (when no native choice control exists)

- `zh-Hant`: 請回覆「選 A」、「選 B」……，或直接貼上要進入前置作業作品書的題名。
- `en`: Reply "Choose A", "Choose B" and so on, or paste the title you want turned into the full research plan.
- `ja`: 「Aにする」「Bにする」のように返信するか、計画書にしたいテーマ名をそのまま貼り付けてください。

### Full-version line (end of quick triage)

- `zh-Hant`: 想看完整的比較表和評分，請回覆「完整版」。
- `en`: Reply "full version" for the complete comparison table and scores.
- `ja`: くわしい比較表と点数を見たいときは「くわしく」と返信してください。

### Validation verdict words

| Code | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| Ready | 可開始 | Ready | 開始可 |
| Conditionally ready | 有條件可開始 | Conditionally ready | 条件付きで開始可 |
| Not ready | 尚不可開始 | Not ready | まだ開始不可 |

### Gate and status words

| Code | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| Pass | 通過 | Pass | 合格 |
| Conditional pass | 有條件通過 | Conditional pass | 条件付き合格 |
| Fail | 不通過 | Fail | 不合格 |
| Verified / Unverified | 已查證／未查證 | Verified / Unverified | 確認済み／未確認 |
| Found / Not found / Unsure | 已找到／未找到／不確定 | Found / Not found / Unsure | あり／なし／不明 |

## 4. Phase-1 headings

| ID | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| P1 | 證據盤點 | Evidence ledger | 根拠の整理 |
| P2 | 題材診斷與相似研究 | Seed diagnosis and prior work | テーマの診断と先行研究 |
| P3 | 候選題目比較 | Candidate comparison | 候補テーマの比較 |
| P4 | 候選卡 | Candidate cards | 候補カード |
| P5 | 推薦與選擇 | Recommendation and choice | おすすめと選択 |

Candidate-card field labels:

| `zh-Hant` | `en` | `ja` |
|---|---|---|
| 核心問題 | Core question | 中心となる問い |
| 要量到的證據 | Evidence to measure | 測る証拠 |
| 創新類型／缺口 | Contribution type / gap | 新しさの種類／研究の空白 |
| 硬性關卡 | Hard gates | 必須チェック |
| 預估週數 | Estimated weeks | 目安の週数 |
| 主要設備 | Key equipment | 主な道具 |
| 最大風險 | Biggest risk | 最大のリスク |
| 重疊等級與新穎性 | Overlap level and novelty gate | 重なりと新しさ |
| 備案 | Fallback | 代わりの案 |

Score-column labels (same order as `evaluation-framework.md`):

| `zh-Hant` | `en` | `ja` |
|---|---|---|
| 可研究性 | Researchability | 研究しやすさ |
| 機制深度 | Mechanism depth | しくみの深さ |
| 新穎性 | Novelty | 新しさ |
| 年段適切性 | Age suitability | 学年への適切さ |
| 學生主體性 | Student ownership | 児童の主体性 |
| 可量測性 | Measurability | 測定のしやすさ |
| 實驗控制 | Experimental control | 実験の統制 |
| 安全與倫理 | Safety and ethics | 安全と倫理 |
| 成本與材料 | Cost and materials | 費用と材料 |
| 真實情境價值 | Real-world value | 実生活での価値 |
| 展示與競爭力 | Presentation strength | 発表での強さ |

Quick-triage headings:

| ID | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| Q1 | 快速判斷 | Quick verdict | ひとことで判定 |
| Q2 | 已經有人做過的 | Already done | すでにある研究 |
| Q3 | 三個研究方向 | Three directions | 3つの研究の方向 |
| Q4 | 推薦與選擇 | Recommendation and choice | おすすめと選択 |

Verdict words for Q1:

| Code | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| Go | 可以做 | Go | 取り組める |
| Conditional | 有條件可以做 | Conditional | 条件付きで取り組める |
| Redesign | 需要改題 | Redesign | テーマの作り直しが必要 |

## 5. Phase-2 research-plan headings

Section IDs follow `prework-report-template.md`.

| ID | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| S0 | 封面資訊 | Cover information | 表紙情報 |
| S1 | 摘要 | Abstract | 要旨 |
| S2 | 壹、題目形成、撞題檢核與評估 | 1. Topic formation, overlap check and evaluation | 1. テーマの成り立ち・重複チェック・評価 |
| S3 | 貳、研究背景與動機 | 2. Background and motivation | 2. 研究の背景と動機 |
| S4 | 參、研究問題、假設與研究目的 | 3. Research question, prediction and purposes | 3. 研究の問い・予想・目的 |
| S5 | 肆、研究架構 | 4. Research framework | 4. 研究の全体構成 |
| S6 | 伍、材料、工具與設備 | 5. Materials, tools and equipment | 5. 材料・道具・装置 |
| S7 | 陸、研究過程與方法 | 6. Procedures and methods | 6. 研究の手順と方法 |
| S8 | 柒、資料處理與分析 | 7. Data processing and analysis | 7. データの処理と分析 |
| S9 | 捌、原型設計或真實情境驗證 | 8. Prototype or real-world validation | 8. 試作または実環境での検証 |
| S10 | 玖、材料與設備取得、製作及校正 | 9. Sourcing, building and calibrating equipment | 9. 材料・装置の入手、製作、校正 |
| S11 | 拾、安全、倫理與環境風險 | 10. Safety, ethics and environmental risk | 10. 安全・倫理・環境へのリスク |
| S12 | 拾壹、預期結果與判讀規則 | 11. Expected patterns and interpretation rules | 11. 予想される結果と判断のルール |
| S13 | 拾貳、可行性、預算與時程 | 12. Feasibility, budget and schedule | 12. 実現可能性・予算・日程 |
| S14 | 拾參、失敗模式與備案 | 13. Failure modes and fallbacks | 13. 失敗のパターンと代わりの案 |
| S15 | 拾肆、科展亮點與競爭力強化 | 14. Strengths and how to sharpen them | 14. 作品の強みと磨き方 |
| S16 | 拾伍、Stage Gates | 15. Stage gates | 15. ステージゲート |
| S17 | 拾陸、參考文獻 | 16. References | 16. 参考文献 |
| S18 | 拾柒、下一步行動 | 17. Next actions | 17. 次にやること |
| SV | 最終檢核 | Final validation | 最終チェック |

Sub-headings inside a section: translate from the template naturally. Keep the regional numbering style (Taiwan: 一、二、三; Japan and English: 1.1, 1.2 or (1), (2)).

## 6. Experiment-table labels (the 18 fields)

| # | `zh-Hant` | `en` | `ja` |
|---:|---|---|---|
| 1 | 研究目的 | Research purpose | 研究の目的 |
| 2 | 實驗編號／名稱 | Experiment ID / name | 実験番号／名前 |
| 3 | 核心問題 | Core question | 中心となる問い |
| 4 | 科學機制 | Scientific mechanism | 科学的なしくみ |
| 5 | 操縱變因 | Independent variable | 変える条件 |
| 6 | 應變變因 | Dependent variable | 測る結果 |
| 7 | 控制變因 | Controlled variables | そろえる条件 |
| 8 | 對照組／基準線 | Control / baseline | 対照／基準 |
| 9 | 實驗組 | Experimental groups | 実験群 |
| 10 | 樣本數／重複次數 | Sample size / repeats | 数と繰り返し回数 |
| 11 | 材料與設備 | Materials and equipment | 材料と道具 |
| 12 | 校正／前導試驗 | Calibration / pilot | 校正／予備実験 |
| 13 | 操作步驟 | Procedure | 手順 |
| 14 | 原始資料欄位與單位 | Raw-data fields and units | 記録する項目と単位 |
| 15 | 分析方法／圖表 | Analysis / graphs | 分析方法／グラフ |
| 16 | 無效資料、停止與重做規則 | Invalid-data, stop and redo rules | 無効データ・中止・やり直しのルール |
| 17 | 與既有研究差異／研究缺口 | Difference from prior work / gap | 先行研究との違い／研究の空白 |
| 18 | 成功判定與下一步 | Success criterion and next step | 成功の基準と次の一歩 |

## 7. Student topic card headings

| ID | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| C1 | 我想知道什麼 | What I want to find out | 調べたいこと |
| C2 | 我的預測 | My prediction | わたしの予想 |
| C3 | 我改變／我測量／我保持一樣 | What I change / what I measure / what I keep the same | 変えること／測ること／そろえること |
| C4 | 我需要的東西 | Things I need | 用意するもの |
| C5 | 實驗步驟 | Steps | 実験の手順 |
| C6 | 我的紀錄表 | My record table | 記録表 |
| C7 | 注意安全 | Stay safe | 安全のために |
| C8 | 我怎麼知道結果 | How I will know | 結果の見方 |
| C9 | 什麼時候要問老師 | When to ask my teacher | 先生に聞くとき |
| Tag | 【大人陪同】 | [With an adult] | 【大人といっしょに】 |

## 8. Grade-band names

| Band | `zh-Hant` | `en` | `ja` |
|---|---|---|---|
| Elementary | 國小（中高年級） | Elementary (primary) | 小学校 |
| Lower-secondary | 國中 | Middle school / lower secondary | 中学校 |

## 9. Terminology notes

- `zh-Hant`: use Taiwan terms (操縱變因、應變變因、控制變因、對照組、作品說明書). Avoid Mainland terms such as 自變量／因變量.
- `ja`: for elementary readers prefer plain words (変える条件・そろえる条件・測る結果); add 独立変数／従属変数 in brackets only for teacher-facing text.
- `en`: say "independent / dependent / controlled variable"; for young students "what we change / what we measure / what we keep the same" may be added in brackets.
