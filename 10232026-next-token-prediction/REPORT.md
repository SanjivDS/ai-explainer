# Explainer — How LLMs Generate Text - Next-Token Prediction

**Week:** 19–25 Oct
**Type:** STEM / AI explainer — Deep Dive — Transformers & LLMs

- **Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
- **Log:** [FRICTIONAL.md](FRICTIONAL.md)

## What it covers

How a language model scores every possible next token, turns the scores into probabilities, and lets a decoding rule (greedy, sampling, temperature or top-p) choose the token that is appended before the loop repeats, so prediction and selection become visibly separate steps.

17 beats · 5:18.3 · 3840×2160, 24 fps. Beat by beat in [beatsheet.md](beatsheet.md); narration in
[script.md](script.md).

## Why this topic, this week

Follows Transformers: once the architecture is clear, the next question is how it actually produces text, one token at a time.

## Limits

- Source files for the video: see the Drive link above.
- Oversimplified by design: one worked example and the core idea, without proofs or edge cases. The figures on screen were checked against the script during review; anything further is noted in [FRICTIONAL.md](FRICTIONAL.md).
