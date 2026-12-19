# Frictional log — Explainer: RAG Pipeline - Chunking → Retrieval → Context → Generation

## 2026-10-24 — one question through four stages, and a chunk split that lost its condition

- **Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
- **Report:** [REPORT.md](REPORT.md)

**What I was working on.** The third RAG video: one question traced through the
pipeline, separating preparation from question time. It covers how chunking can
break the meaning, indexing and retrieval, why candidates are not yet context,
assembling the actual prompt, spending context carefully, checking the generated
claim, removing the evidence, and locating which stage failed. Native 3840×2160
on the older Confusion Matrix template, Sanjiv persona, no bottom-right footer and
no beat-sheet footnote.

**What I tried, and what I expected.**
- I requested it at 10:48 on 24 Oct and approved the plan at 10:59. The worked
  example is a fictional manual and the question "Can I reset Atlas offline
  without losing saved settings?", executed locally in `evidence/pipeline.py`.
- The plan targeted about 6 minutes. The measured narration came to 5:34.
- [CHECK: what you expected going in, e.g. that the Atlas-style example from What
  Is RAG would carry over, so the focus could be on what goes wrong at each stage.]

**Where it resisted, and what I did next.**
- **The run stopped after approval.** I resumed it with "continue" at 16:01. It
  most likely stopped at a usage limit. The master was compiled at 16:06.
- **Every number was executed.** Splitting A1 by sentence scores 2 and 2, and the
  top-ranked half loses the condition that the reset works only offline and keeps
  saved settings. Keeping A1 whole
  scores 4 against 1 for A2. The product filter excludes the Beacon passage. The
  assembled prompt keeps A1's ID and full text, and both it and a missing-evidence
  variant are saved.
- **No answers were generated.** With A1 removed, A2 remains but doesn't answer
  the reset question. The expected abstention is an authored target, not measured
  model behavior. Neither prompt was sent to a model.
- **Scope was stated, not implied.** The context-position effect is limited to
  the models and tasks in Liu et al., with no universal ordering rule. Citation
  presence alone is not treated as support. No token counts, benchmarks or
  universal chunk sizes are claimed.
- **Frame review found two spacing problems.** The B03 passage cards and the B11
  answer/evidence blocks were too close. Both were given more space before the
  final export.
- **Whitespace vs GATE V.** B08, B09, B11 and B14 keep deliberate whitespace,
  documented per beat. No shared validator changed.
- **The wider footer scan picked up B09's note.** The candidates were B09's
  centered prompt note, not a handle. The actual footer area stayed empty.
- **Audio check limits.** ASR word similarity 0.85–1.00 across all 17 tracks, with
  no direct listening.

**Outcome.** 3840×2160, 24 fps, 5:34.5, 17 beats (12 native teaching, 5 template
bookends). GATE T pass on all 17; GATE V 0 blocker / 0 major (34 samples);
sharpness pass (median Laplacian variance 428.9; lowest B14 at 42%). All 669
timeline samples (34 contact sheets) and 85 boundary checkpoints reviewed. Full
decode passed, no black intervals, 649 footer samples clear, master peak 0.6362.
118 caption cues.

**What the AI tools contributed, and what I did with it.**
- Mine: the topic and title, the plan approval, and reviewing the cut. [CHECK:
  was the broken-chunk example, or the "locate the failing stage" diagnosis, your
  idea or Codex's?]
- Codex's: the script and storyboard, the fictional manual and executed pipeline,
  the source check against Anthropic, Lewis et al., Sentence Transformers, Liu et
  al. and Microsoft, the native scenes, the spacing repairs, and the QC above.
