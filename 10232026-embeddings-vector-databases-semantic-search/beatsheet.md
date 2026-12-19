# Embeddings + Vector Databases + Semantic Search — Beat Sheet

**Slug:** `embeddings-vector-databases-semantic-search` · **Series:** Deep Dive — RAG · **Voice:** Kokoro `am_onyx`
**Master:** 3840×2160, 24 fps · 5:11.9

Generated from [`beat_sheet.json`](beat_sheet.json), the source of truth. Durations are the measured
Kokoro narration (`actual_duration_s`); start times are cumulative narration and can differ from the
master by beat padding.

| # | Act | Start | Dur | Lane | Pattern / scene | What's on screen |
|---|---|---|---|---|---|---|
| B00 | The Search | 0:00.0 | 17.9s | Remotion | ClaudeComposerAsk | Ciao, Sanjiv composer. Prompt: Explain semantic search with a tiny vector collection. Retain @sanjiv chip and agenda Embed / Store / Search. |
| B01 | The Big Picture | 0:17.9 | 15.9s | Remotion | BrutalistHesitantWriter | Old-template overview: type Search finds matching words. Revise matching words to related representations. Hold final statement. Seed 231023; lead si… |
| B02 | Three Different Jobs | 0:33.8 | 20.4s | Manim | B02_Scene | Reveal text → embedding model → vector, then vector plus metadata → collection, then query → ranked documents. Three staged panels; no full pipeline… |
| B03 | A Learned Representation | 0:54.3 | 20.6s | Manim | B03_Scene | Sentence card passes through encoder; output vector appears. Show schematic high-dimensional dots collapsing into clearly labeled conceptual 2D view.… |
| B04 | Build the Collection | 1:14.9 | 18.7s | Manim | B04_Scene | Split one short fictional help page into two self-contained passages. Transform a passage to a record with ID, text, vector, product and version. Hig… |
| B05 | Encode the Query | 1:33.7 | 20.3s | Manim | B05_Scene | Question How do I recover my account? enters compatible query encoder; document vectors stay fixed. Two paths meet at comparison. Label conceptual, n… |
| B06 | Measure the Angle | 1:53.9 | 20.3s | Manim | B06_Scene | Structured cosine fraction q dot d over norms; highlight numerator then denominator. Two nonzero arrows rotate to show angle. Label cosine score, not… |
| B07 | A Tiny Executable Example | 2:14.2 | 21.0s | Manim | B07_Scene | Persistent Constructed vectors — not model outputs label. Show q=(1,0), A=(0.8,0.6), B=(0.6,0.8), C=(0,1). Reveal exact computed scores one at a time… |
| B08 | Rank, Then Apply the Requirement | 2:35.2 | 19.2s | Manim | B08_Scene | A 0.8 old-version; B 0.6 current-version; C 0 current-version. First reveal all ranking, then eligibility version=current and filtered B,C. Do not im… |
| B09 | Search at Scale | 2:54.5 | 22.1s | Manim | B09_Scene | Left: exact scan visits every dot. Clear, then graph sketch visits subset; hold Approximate search may miss an exact neighbor. No fabricated latency… |
| B10 | Related Can Still Be Wrong | 3:16.6 | 21.3s | Manim | B10_Scene | Two hypothetical passages: Resetting your password unlocks access / Resetting your password does not unlock access. Highlight does not. Show similar… |
| B11 | Improve the Candidate List | 3:37.9 | 21.6s | Manim | B11_Scene | Keyword and dense search feed one candidate tray; reranker examines query and passage pairs; human-labeled evaluation set checks outcomes. Stage each… |
| B12 | Where RAG Fits | 3:59.6 | 19.0s | Manim | B12_Scene | Retrieved passage cards branch: search results to user, or context to language model then answer. Clear branch before next. Search independent of gen… |
| B13 | The Verdict | 4:18.5 | 20.5s | Remotion | ClaudeVerdictArtifact | Old artifact page; three successive verdict lines: Embeddings represent / Databases retrieve / Evaluation decides usefulness. |
| B14 | Your Turn | 4:39.0 | 20.3s | Remotion | ClaudeComposerAsk | Your turn composer with exact spoken prompt; after typing hold rubric: correct cosine / correct filter / honest interpretation. Keep @sanjiv chip. |
| B15 | Embeddings to Search | 4:59.3 | 12.3s | Remotion | ClaudeTitleOutro | Old-template centered closing title, split into readable title and subtitle: Embeddings to Search / Vector Databases & Semantic Search. Centered @san… |

11 Manim beats (code in [`scenes.py`](scenes.py)) · 5 Remotion beats.
