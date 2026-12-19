# Fine-Tuning vs Prompt Engineering vs In-Context Learning — Beat Sheet

**Slug:** `fine-tuning-prompt-engineering-in-context-learning` · **Series:** Deep Dive — Transformers & LLMs · **Voice:** Kokoro `am_onyx`
**Master:** 3840×2160, 24 fps · 5:39.5

Generated from [`beat_sheet.json`](beat_sheet.json), the source of truth. Durations are the measured
Kokoro narration (`actual_duration_s`); start times are cumulative narration and can differ from the
master by beat padding.

| # | Act | Start | Dur | Lane | Pattern / scene | What's on screen |
|---|---|---|---|---|---|---|
| B00 | The Question | 0:00.0 | 18.7s | Remotion | ClaudeComposerAsk | Open on Bonjour, Sanjiv. Type the request: Compare instructions, examples in context, and fine-tuning using one ticket-routing task. Reveal @sanjiv c… |
| B01 | The Big Picture | 0:18.7 | 16.6s | Remotion | BrutalistHesitantWriter | Old-template overview types: Adaptation changes weights. Correct the single token weights to context or trained parameters. Hold final sentence: Adap… |
| B02 | Two Places to Change Behavior | 0:35.4 | 20.8s | Manim | B02_Scene | Draw two separated lanes: inference context flowing into a model, and training data flowing through loss and optimizer to saved parameters. Place ins… |
| B03 | One Task, One Answer Key | 0:56.1 | 19.0s | Manim | B03_Scene | Reveal constructed task policy: money issues → BILLING; sign-in issues → ACCESS. Then reveal ticket: I was charged twice. Move ticket beside an answe… |
| B04 | Prompt Engineering: State the Rule | 1:15.1 | 19.4s | Manim | B04_Scene | Build a prompt specimen one block at a time, not a chat response: instruction, label definitions, output constraint, ticket. Show exact specimen from… |
| B05 | In-Context Learning: Show the Pattern | 1:34.6 | 19.4s | Manim | B05_Scene | Retain compact rule header; insert two complete demonstrations from prompts.json before the new ticket. Highlight example input and label together, o… |
| B06 | What Learning Means Here | 1:53.9 | 22.8s | Manim | B06_Scene | Animate example tokens and query entering a fixed model; internal activation tiles change while parameter tile remains locked. Remove demonstrations… |
| B07 | Fine-Tuning: Train on Examples | 2:16.7 | 21.8s | Manim | B07_Scene | Separate labeled training pairs from the inference prompt. Send pairs through prediction → target comparison → loss → optimizer. Only the optimizer a… |
| B08 | One Update You Can Calculate | 2:38.5 | 21.6s | Manim | B08_Scene | Use executed evidence/results.json. Clearly label Toy binary classifier — not an LLM. Show x=1, target=1, weight .4, sigmoid prediction .5987. Reveal… |
| B09 | Fine-Tuning Can Train an Adapter | 3:00.2 | 21.6s | Manim | B09_Scene | Draw full tuning with editable model weights, then LoRA with a frozen base path plus a small trainable adapter path. Save adapter separately and reco… |
| B10 | Combine the Methods | 3:21.8 | 21.8s | Manim | B10_Scene | Bring saved adapted model into inference lane. Add instruction block, optional demonstration block, then new ticket. Illuminate inputs sequentially a… |
| B11 | A Conflicting Demonstration | 3:43.6 | 21.6s | Manim | B11_Scene | Show rule money→BILLING beside deliberately conflicting demonstration I need a refund→ACCESS; clearly label Conflict test, not model result. Mark con… |
| B12 | Compare on Unseen Tickets | 4:05.3 | 22.8s | Manim | B12_Scene | Draw train, development and locked test partitions; examples for few-shot prompts come only from training pool. Reveal three rows instruction-only, f… |
| B13 | Choose Based on the Failure | 4:28.1 | 21.5s | Manim | B13_Scene | Animate decision branches from observed failures: unclear specification→improve instructions; hard-to-describe pattern→try representative examples; r… |
| B14 | The Verdict | 4:49.6 | 20.0s | Remotion | ClaudeVerdictArtifact | Reveal three short artifact lines: Design the input. Demonstrate in context. Train parameters. Add conclusion: Combine when useful; judge on held-out… |
| B15 | Your Turn | 5:09.6 | 21.5s | Remotion | ClaudeComposerAsk | Type exact handoff prompt from narration into old-template composer with Your turn. Retain @sanjiv chip and rubric lines below. Reveal rubric: same p… |
| B16 | Fine-Tuning vs Prompt Engineering vs In-Context Learning | 5:31.1 | 8.0s | Remotion | ClaudeTitleOutro | Restate exact episode title across balanced serif lines; centered @sanjiv handle and older-template crisp mascot. No corner footer. No Liam. End with… |

12 Manim beats (code in [`scenes.py`](scenes.py)) · 5 Remotion beats.
