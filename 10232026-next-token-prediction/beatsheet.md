# How LLMs Generate Text - Next-Token Prediction — Beat Sheet

**Slug:** `next-token-prediction` · **Series:** Deep Dive — Transformers & LLMs · **Voice:** Kokoro `am_onyx`
**Master:** 3840×2160, 24 fps · 5:18.3

Generated from [`beat_sheet.json`](beat_sheet.json), the source of truth. Durations are the measured
Kokoro narration (`actual_duration_s`); start times are cumulative narration and can differ from the
master by beat padding.

| # | Act | Start | Dur | Lane | Pattern / scene | What's on screen |
|---|---|---|---|---|---|---|
| B00 | The Question | 0:00.0 | 16.7s | Remotion | ClaudeComposerAsk | ClaudeComposerAsk: Hola, Sanjiv. Retain @sanjiv chip and agenda: Predict / Choose / Repeat. Actual ask: Animate a tiny next-token generator with supp… |
| B01 | The Big Picture | 0:16.7 | 18.5s | Remotion | BrutalistHesitantWriter | BrutalistHesitantWriter, old-template correction: Text arrives in one step. Replace one with repeated. Final: Text arrives in repeated steps. Then sh… |
| B02 | The Generation Loop | 0:35.2 | 19.0s | Manim | B02_Scene | B02_Scene: draw context → model → scores → selection → appended token; return path outside node labels. Highlight each operation in narration order. |
| B03 | Tokens Into Scores | 0:54.2 | 20.5s | Manim | B03_Scene | B03_Scene: schematic token chips feed embeddings and causal Transformer blocks; last-position vector expands to vocabulary-score rows. Separate posit… |
| B04 | A Tiny Vocabulary | 1:14.7 | 18.2s | Manim | B04_Scene | B04_Scene: label Constructed toy vocabulary. Prompt I would like → three output tokens with visible leading-space markers: tea, coffee, juice. Scores… |
| B05 | Scores Become Probabilities | 1:32.9 | 20.0s | Manim | B05_Scene | B05_Scene: staged structured softmax formula and glossary: z score, i candidate index, j summed index, p probability. Exponentials → normalized bars… |
| B06 | Greedy or Sampled | 1:52.9 | 18.4s | Manim | B06_Scene | B06_Scene: same distribution in two lanes. Greedy selects tea. Sampling uses cumulative intervals [0,.665), [.665,.910), [.910,1); recorded draw .800… |
| B07 | Append and Predict Again | 2:11.3 | 18.9s | Manim | B07_Scene | B07_Scene: coffee chip moves into prompt I would like coffee. Clear old score bars before a fresh, unnumbered next-score schematic. Loop arrow closes… |
| B08 | Temperature Changes the Distribution | 2:30.2 | 20.4s | Manim | B08_Scene | B08_Scene: same scores; T=.5,1,2; bars morph with consistent axis. Tea probabilities 86.7%,66.5%,50.6%. Structured p_i(T) formula; T>0; greedy shown… |
| B09 | Top-p Keeps a Probability Budget | 2:50.7 | 20.6s | Manim | B09_Scene | B09_Scene: baseline T=1; sorted cumulative masses .665,.910,1.0. Threshold .8 includes first two; remove juice; renormalize to73.1%,26.9%. Keep cross… |
| B10 | Where the Scores Come From | 3:11.3 | 20.5s | Manim | B10_Scene | B10_Scene: shifted input [START,I,drink] / target [I,drink,tea]; future targets shielded. One observed target highlighted; loss sends gradient arrow… |
| B11 | A Greedy Choice Can Lose | 3:31.8 | 19.7s | Manim | B11_Scene | B11_Scene: constructed two-step tree, root A .6 / B .4; A→X .51,Y .49; B→X .99,Y .01; all paths end EOS probability1. Highlight greedy AX .306 versus… |
| B12 | How Generation Stops | 3:51.5 | 18.8s | Manim | B12_Scene | B12_Scene: loop branches to EOS, configured stop condition, or token limit. Render token IDs into visible text; special EOS removed from displayed se… |
| B13 | Test the Decoder | 4:10.3 | 21.9s | Manim | B13_Scene | B13_Scene: recorded evidence/results.json rendered as four sequential assertions: sum=1; T=.5 increases leader mass; top-p excludes juice; greedy AX… |
| B14 | The Verdict | 4:32.2 | 20.5s | Remotion | ClaudeVerdictArtifact | ClaudeVerdictArtifact in older template: Predict scores / Choose a token / Append and repeat / Check claims separately. |
| B15 | Your Turn | 4:52.6 | 19.0s | Remotion | ClaudeComposerAsk | ClaudeComposerAsk: exact first three narration sentences as command; @sanjiv chip and agenda; results include probability sum, candidate set, greedy… |
| B16 | How LLMs Generate Text | 5:11.6 | 6.4s | Remotion | ClaudeTitleOutro | ClaudeTitleOutro exact episode title wrapped safely; centered @sanjiv retained, no bottom-right footer; old mascot treatment. |

12 Manim beats (code in [`scenes.py`](scenes.py)) · 5 Remotion beats.
