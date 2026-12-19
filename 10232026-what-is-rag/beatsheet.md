# What Is RAG and Why Do LLMs Need It? — Beat Sheet

**Slug:** `what-is-rag` · **Series:** Deep Dive — RAG · **Voice:** Kokoro `am_onyx`
**Master:** 3840×2160, 24 fps · 4:55.6

Generated from [`beat_sheet.json`](beat_sheet.json), the source of truth. Durations are the measured
Kokoro narration (`actual_duration_s`); start times are cumulative narration and can differ from the
master by beat padding.

| # | Act | Start | Dur | Lane | Pattern / scene | What's on screen |
|---|---|---|---|---|---|---|
| B00 | The Question | 0:00.0 | 17.9s | Remotion | ClaudeComposerAsk | Open on Hola, Sanjiv in the old composer. Type: Explain RAG using a small fictional product manual. Reveal @sanjiv chip and agenda: Retrieve / Ground… |
| B01 | The Big Picture | 0:17.9 | 14.1s | Remotion | BrutalistHesitantWriter | Type RAG supplies answers. Correct answers to evidence. Hold: RAG supplies evidence. Seed 231026; lead silence 0.8 seconds; correction must finish be… |
| B02 | Retrieve, Augment, Generate | 0:32.0 | 19.2s | Manim | B02_Scene | Draw three stages in sequence: Retrieve → Augment → Generate. Move a question through search, selected passages into a context container, then contex… |
| B03 | The Missing Manual | 0:51.2 | 18.3s | Manim | B03_Scene | Reveal fictional Atlas lamp manual v2, section Battery: runtime eight hours; charging three hours. Put the question How long does the Atlas lamp take… |
| B04 | Prepare the Collection | 1:09.5 | 20.0s | Manim | B04_Scene | Split the constructed manual at section boundaries. Preserve title, version, section and chunk ID on cards. Move cards into a searchable index; no ar… |
| B05 | Two Ways to Search | 1:29.5 | 19.1s | Manim | B05_Scene | Two search lanes: exact Atlas term highlights, then conceptual relation charge ↔ recharge. Label semantic view schematic; no invented vector coordina… |
| B06 | Run a Tiny Retriever | 1:48.6 | 18.7s | Manim | B06_Scene | Render actual evidence/retrieve.py output in a native code/output view. Three chunk IDs move into ranked rows, ordered by computed distinct query-ter… |
| B07 | Build the Context | 2:07.3 | 20.6s | Manim | B07_Scene | Selected A1 passage moves into a three-zone input: instruction / evidence with source ID / question. Show the exact prompt saved by the executable. M… |
| B08 | An Answer With Support | 2:27.8 | 19.3s | Manim | B08_Scene | Display constructed answer key: The Atlas lamp takes three hours to charge [A1]. Connect three hours to exact source sentence; then highlight eight-h… |
| B09 | Break the Retrieval | 2:47.1 | 20.5s | Manim | B09_Scene | Remove A1 and rerun identical code. Show remaining shipping and other-product passages with computed rankings. Expected behavior card: insufficient e… |
| B10 | Relevant Can Still Be Old | 3:07.6 | 20.7s | Manim | B10_Scene | Introduce fictional archived v1: five-hour charging. Show old and current versions side by side for at least two seconds. Version/date filter selects… |
| B11 | Check Both Halves | 3:28.3 | 19.8s | Manim | B11_Scene | Build evaluation rows progressively: answerable / absent / conflicting. Columns: supporting passage retrieved? answer supported? citation correct? un… |
| B12 | When It Earns Its Place | 3:48.1 | 20.1s | Manim | B12_Scene | Branch from task into external changing knowledge → retrieval; short supplied document → direct context; creative drafting → retrieval optional. Show… |
| B13 | The Verdict | 4:08.2 | 19.5s | Remotion | ClaudeVerdictArtifact | Old verdict artifact with four revealed lines: Find relevant evidence / Preserve source context / Generate with support / Test missing and stale evid… |
| B14 | Your Turn | 4:27.7 | 21.8s | Remotion | ClaudeComposerAsk | Old composer, greeting Your turn. Type handoff prompt verbatim. Keep @sanjiv chip and rubric lines below it; no corner footer. Output: TRACE each cla… |
| B15 | Title Outro | 4:49.5 | 5.7s | Remotion | ClaudeTitleOutro | Restate exact episode title in old serif poster layout. Centered @sanjiv beneath; crisp pixel mascot; no bottom-right wordmark. |

11 Manim beats (code in [`scenes.py`](scenes.py)) · 5 Remotion beats.
