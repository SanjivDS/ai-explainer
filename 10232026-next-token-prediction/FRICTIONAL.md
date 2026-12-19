# Frictional log — Explainer: How LLMs Generate Text - Next-Token Prediction

## 2026-10-22 — one toy vocabulary, four decoding rules, and a trigger that didn't fire

- **Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
- **Report:** [REPORT.md](REPORT.md)

**What I was working on.** The second LLM video, following Transformers: how a
decoder-only model turns context into vocabulary scores, how softmax turns those
scores into probabilities, and how a decoding rule (greedy, sampling, temperature,
top-p) picks the token that gets appended before the loop runs again. It also
covers where the scores come from in training and how generation stops. Native
3840×2160 on the older Confusion Matrix template, reusing the Transformers reel
pipeline, Sanjiv persona, no bottom-right footer and no beat-sheet footnote.

**What I tried, and what I expected.**
- I requested it at 08:19 on 22 Oct and approved the plan at 08:31. The worked
  example is a constructed three-token vocabulary (" tea", " coffee", " juice")
  after "I would like", with supplied logits 2, 1 and 0, executed locally in
  `evidence/decoding.py`.
- [CHECK: what you expected going in, e.g. that the Transformers pipeline and
  math setup would carry straight over, so the focus could be on the difference
  between the model's prediction and the decoding rule's choice.]

**Where it resisted, and what I did next.**
- **The run stopped after approval.** I resumed it with "continue" at 14:11. It
  most likely stopped at a usage limit. The master was compiled at 14:16.
- **The overview correction didn't trigger.** The renderer matches single tokens,
  so the two-word trigger never fired. The opening line became "Text arrives
  instantly.", with "instantly" replaced by "in repeated steps". The approved
  wording and narration were kept.
- **Frame review found two clarity problems.** An ambiguous whitespace glyph was
  replaced with [space] labels, and the causal-mask rows got labels.
- **Every number was executed, not asserted.** Softmax gives .6652, .2447 and
  .0900. A sampling draw of .8 falls in coffee's interval. Temperature .5 and 2
  give leading probabilities .8668 and .5065, and top-p .8 keeps tea and coffee
  (cumulative .9100), renormalized to .7311 / .2689. An exhaustive two-step tree
  (AX .306, AY .294, BX .396, BY .004) shows greedy need not find the most
  probable sequence. Displayed values are rounded; calculations use full precision.
- **Scope was stated, not implied.** Three tokens are the entire toy vocabulary,
  token boundaries are illustrative, and no real tokenizer or model inference is
  claimed. Temperature stays strictly positive, with greedy as a separate branch.
  Sampling controls are not presented as fact-checking.
- **The renderer needed escalation.** The default sandbox stopped Chromium from
  starting, so the authorized renderer was rerun with escalated execution.
- **A 40 ms caption overlap.** ASR heard "Hola" as "Ola", and the aligner gave it
  a zero-length interval. The greeting was interpolated over frames 0–9; narration
  and video were unchanged.
- **Whitespace vs GATE V.** B03, B07 and B13 were flagged for midpoint underfill.
  Each is a progressive reveal, documented per beat. No global validator changed.
- **The build leans on temporary folders.** `build.sh` points `PYTHONPATH` at
  `/private/tmp/transformers-math-deps` and `MPLCONFIGDIR` at `/private/tmp/cnn-mpl`.
- **Audio check limits.** ASR and signal checks only, with no direct listening.

**Outcome.** 3840×2160, 24 fps, 5:18.3, 17 beats (12 native teaching, 5 template
bookends). GATE T pass on all 17; GATE V 0 blocker / 0 major (34 samples);
sharpness pass (median Laplacian variance 314.9; lowest B16 at 50%). All 637
timeline samples (32 contact sheets) and 85 beat samples reviewed. Full decode
passed, no black intervals, 623 footer samples clear, master peak 0.6604. 118
caption cues.

**What the AI tools contributed, and what I did with it.**
- Mine: the topic and title, the plan approval, and reviewing the cut. [CHECK:
  was the tea/coffee/juice toy vocabulary, or the "greedy choice can lose" tree,
  your idea or Codex's?]
- Codex's: the script and storyboard, the constructed decoding example and its
  execution, the source check against Hugging Face and D2L, the Manim scenes, the
  trigger and caption repairs, and the QC above.
