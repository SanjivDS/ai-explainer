# RAG Pipeline - Chunking → Retrieval → Context → Generation — Beat Sheet

**Slug:** `rag-pipeline` · **Series:** Deep Dive — RAG · **Voice:** Kokoro `am_onyx`
**Master:** 3840×2160, 24 fps · 5:34.5

Generated from [`beat_sheet.json`](beat_sheet.json), the source of truth. Durations are the measured
Kokoro narration (`actual_duration_s`); start times are cumulative narration and can differ from the
master by beat padding.

| # | Act | Start | Dur | Lane | Pattern / scene | What's on screen |
|---|---|---|---|---|---|---|
| B00 | One Question, Four Stages | 0:00.0 | 18.6s | Remotion | ClaudeComposerAsk | Namaste, Sanjiv. Composer: Trace one question through a RAG pipeline. Keep @sanjiv chip and agenda Chunk / Retrieve / Assemble / Generate. |
| B01 | The Big Picture | 0:18.6 | 16.1s | Remotion | BrutalistHesitantWriter | Type RAG retrieves answers. Correct single trigger answers to evidence. Final: RAG retrieves evidence. Context cards: Preserve / Select / Use. Seed r… |
| B02 | Preparation and Question Time | 0:34.7 | 20.9s | Manim | B02_Scene | Four-stage route in a two-row composition: preparation document→chunks→index; question time query→retrieval→context→generation. Clear labels before a… |
| B03 | The Source and the Question | 0:55.6 | 18.3s | Manim | B03_Scene | Show fictional Atlas reset passage sentence by sentence. Question: Can I reset Atlas offline without losing saved settings? Accent offline and preser… |
| B04 | Chunking Can Break the Meaning | 1:13.9 | 20.3s | Manim | B04_Scene | Cut passage into A1a first sentence / A1b second sentence. Slide panels apart; connector from This to reset breaks. Show missing condition in first c… |
| B05 | Preserve the Unit of Meaning | 1:34.2 | 20.2s | Manim | B05_Scene | Rejoin A1a/A1b into A1. Attach ID, Atlas/current/Reset metadata. Brief overlapping-window illustration then clear. No fixed token-size recommendation. |
| B06 | Index and Retrieve | 1:54.4 | 20.2s | Manim | B06_Scene | Chunk→search index; query enters from above. Candidate tray A1,A2,B1. Alternate lexical/dense labels, then show product/current eligibility. Keep sco… |
| B07 | A Retriever We Can Inspect | 2:14.6 | 22.7s | Manim | B07_Scene | Label Executed keyword-overlap toy — not BM25 or embeddings. Show query terms atlas/reset/offline/settings; split2/2 with A1a tie-break; repaired eli… |
| B08 | Candidates Are Not Yet Context | 2:37.3 | 21.2s | Manim | B08_Scene | A1 moves from candidate tray into selected evidence; A2 stays behind. Show optional rerank and deduplicate as distinct stages, with no fabricated res… |
| B09 | Assemble the Actual Prompt | 2:58.5 | 22.3s | Manim | B09_Scene | Reveal exact excerpt from evidence/assembled-prompt.txt in three stacked panels: instructions / evidence[A1] / question. Only one panel expanded at a… |
| B10 | Spend Context Carefully | 3:20.7 | 19.9s | Manim | B10_Scene | Limited input tray: instructions/question, evidence, output reserve. No exact token totals. Remove duplicate passage; keep condition highlighted. Sho… |
| B11 | Generate, Then Check the Claim | 3:40.7 | 20.3s | Manim | B11_Scene | Assembled input→model→answer target. Persistent Authored answer target — not model output. Exact target from results.json; draw citation connector to… |
| B12 | Remove the Evidence | 4:01.0 | 22.0s | Manim | B12_Scene | Remove A1 from collection. Executed retrieval now selects A2 Updates. Show actual missing-evidence prompt excerpt and authored insufficient-evidence… |
| B13 | Locate the Failing Stage | 4:23.0 | 20.5s | Manim | B13_Scene | Four sequential checkpoints: chunk contains claim+condition; retrieval finds it; context retains it; answer uses it. Show correct-passage diagnostic… |
| B14 | The Verdict | 4:43.5 | 19.2s | Remotion | ClaudeVerdictArtifact | Older artifact layout with lines Preserve meaning / Retrieve candidates / Assemble evidence / Verify the answer. No recurring footer. |
| B15 | Your Turn | 5:02.7 | 22.0s | Remotion | ClaudeComposerAsk | Your turn. Exact spoken prompt in composer; @sanjiv chip; rubric Preserve condition / Trace source ID / Test missing evidence. |
| B16 | RAG Pipeline | 5:24.7 | 9.5s | Remotion | ClaudeTitleOutro | Restate RAG Pipeline — Chunking → Retrieval → Context → Generation in old title layout; centered @sanjiv and mascot; no bottom-right footer. |

12 Manim beats (code in [`scenes.py`](scenes.py)) · 5 Remotion beats.
