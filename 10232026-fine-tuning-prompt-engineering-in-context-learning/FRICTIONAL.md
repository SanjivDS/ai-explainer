# Frictional log — Explainer: Fine-Tuning vs Prompt Engineering vs In-Context Learning

## 2026-10-22 — one ticket-routing task, three ways to change behavior, no invented scores

- **Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
- **Report:** [REPORT.md](REPORT.md)

**What I was working on.** The third LLM video: the difference between changing
what goes into the context (prompt engineering and in-context learning) and
changing trained parameters (fine-tuning). It covers one calculable fine-tuning
update, LoRA adapters, combining the methods, a conflicting demonstration, and a
fair held-out comparison. Native 3840×2160 on the older Confusion Matrix template,
Sanjiv persona, no bottom-right footer.

**What I tried, and what I expected.**
- I requested it at 20:23 on 22 Oct and approved the plan at 20:27. All three
  methods are shown on one constructed ticket-routing task with the same labels
  and a BILLING answer key. The fine-tuning step is a toy logistic update executed
  locally in `evidence/adaptation.py`.
- The plan's scope notes kept it to text prompting (not learned soft prompts),
  few-shot in-context learning, and supervised fine-tuning, with no actual LLM
  response or benchmark claimed.
- [CHECK: what you expected going in, e.g. that a single shared task would make
  the three methods easy to compare, or that the hard part would be showing
  fine-tuning without a real training run.]

**Where it resisted, and what I did next.**
- **The run stopped overnight.** I resumed it with "continue" at 09:52 on 23 Oct.
  It most likely stopped at a usage limit. The master was compiled at 09:57.
- **The update had to be provable.** Weight .4 → .600656, probability .598688 →
  .645806, loss .513015 → .437255, checked against a finite-difference gradient,
  with the toy checkpoint saved and reloaded. It is labeled as not an LLM and not
  evidence of generalization.
- **No model output was faked.** Prompt specimens and expected labels are marked
  as constructed answer keys. The held-out comparison is an authored protocol with
  no fabricated leaderboard, and the conflicting-label outcome is left deliberately
  unknown.
- **Two phrases were changed for clearer speech.** "stochastic runs" became
  "randomized runs", and "names what will be trained" became "specifies the
  parameters to train". B12 and B15 were regenerated, and ASR confirmed the wording.
- **Frame review found four layout problems.** The B04 prompt-panel borders
  touched, the B10 arrowheads clustered at one point, the B08 equation needed
  target y and learning-rate η labels, and the B02 input label and lane heading sat
  too near the safe edge. All were fixed and the rerenders reviewed at 15/50/85%.
- **Whitespace vs GATE V.** B07 and B12 were flagged for midpoint underfill and
  documented as progressive reveals. No shared validator changed.
- **The build leans on temporary folders.** `build.sh` points `PYTHONPATH` at
  `/private/tmp/adaptation-math-deps` and `MPLCONFIGDIR` at `/private/tmp/cnn-mpl`.
- **Audio check limits.** ASR and signal checks only, with no direct listening.

**Outcome.** 3840×2160, 24 fps, 5:39.5, 17 beats (12 native teaching, 5 template
bookends). GATE T pass on all 17; GATE V 0 blocker / 0 major (34 samples);
sharpness pass (median Laplacian variance 355.2; lowest B16 at 50%). All 679
timeline samples (34 contact sheets) and 85 beat samples reviewed. Full decode
passed, no black intervals, 662 footer samples clear, master peak 0.6632. 128
caption cues.

**What the AI tools contributed, and what I did with it.**
- Mine: the topic and title, the plan approval, and reviewing the cut. [CHECK:
  was the single ticket-routing task, or the conflicting-demonstration beat, your
  idea or Codex's?]
- Codex's: the script and storyboard, the constructed prompts and toy update with
  its gradient check, the source check against Brown et al., Hugging Face, LoRA,
  Lu et al. and Anthropic's docs, the Manim scenes, the speech edits, and the QC
  above.
