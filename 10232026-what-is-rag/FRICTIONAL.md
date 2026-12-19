# Frictional log — Explainer: What Is RAG and Why Do LLMs Need It?

## 2026-10-23 — a fictional lamp manual, a broken retrieval, and a title premise corrected

- **Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
- **Report:** [REPORT.md](REPORT.md)

**What I was working on.** The first RAG video: retrieval, augmentation and
generation as separate stages, why a model's training knowledge differs from a
current external document, how a collection is chunked and indexed, and how
retrieved text is assembled into context. It also breaks the retrieval, shows a
relevant but outdated source, and asks when RAG earns its place. Native 3840×2160
on the older Confusion Matrix template, Sanjiv persona, no bottom-right footer.

**What I tried, and what I expected.**
- I requested it at 10:24 on 23 Oct and approved the plan at 10:53. The worked
  example is a constructed manual for a fictional Atlas lamp, with a tiny lexical
  retriever executed locally in `evidence/retrieve.py`. A1 ranks first for "How
  long does the Atlas lamp take to charge?"
- [CHECK: what you expected going in, e.g. that a small fictional manual would
  make retrieval easy to see, or that this would move faster as a mostly
  diagram-led video.]

**Where it resisted, and what I did next.**
- **The run stopped after approval.** I resumed it with "continue" at 18:08. It
  most likely stopped at a usage limit. The master was compiled at 18:16.
- **The title overstates it.** The sources note that LLMs do not universally need
  RAG. The film says RAG can support external-knowledge tasks, can coexist with
  training, and that citations and similarity scores do not guarantee truth.
- **No answers were generated.** The three-hour answer and five-hour archived
  version are a labeled answer key, not model output. Removing A1 shows there is
  not enough supporting evidence left, and the abstention is a desired target,
  not observed behavior. Rankings are distinct-term overlap, not embeddings or BM25.
- **Two lines were rewritten for clearer speech.** The final sentences of B07 and
  B12 were revised and regenerated, and ASR matched both fully.
- **The renderer needed escalation.** A sandbox bootstrap permission failure
  stopped Remotion, so it ran with unsandboxed local Chromium.
- **Frame review found three layout problems.** The B07 prompt container borders
  touched, the B11 evaluation card nearly touched the top row, and the B06 code
  indentation wasn't explicit. All were fixed and checked at full resolution.
- **Whitespace vs GATE V.** The first compile refused six midpoint-underfill cases
  (B02, B03, B04, B09, B10, B12). Each is a spoken-order reveal or a side-by-side
  comparison, documented per beat. No shared validator changed.
- **The footer scan flagged 56 frames.** They were the endings of source notes
  ("answer key", "maintenance" and others), not the @sanjiv handle. The reviewed
  spans were recorded in the reel's footer checker, so new hits still fail.
- **Audio check limits.** ASR and peak checks only, with no direct listening.

**Outcome.** 3840×2160, 24 fps, 4:55.6, 16 beats (11 native teaching, 5 template
bookends). GATE T pass on all 16; GATE V 0 blocker / 0 major (32 samples);
sharpness pass (median Laplacian variance 392.1; lowest B15 at 33%). All 591
timeline samples (30 contact sheets) and 80 beat samples reviewed. Full decode
passed, no black intervals, 579 footer samples clear, master peak 0.5703. 114
caption cues.

**What the AI tools contributed, and what I did with it.**
- Mine: the topic and title, the plan approval, and reviewing the cut. [CHECK:
  was the fictional lamp manual, or the "relevant can still be old" version
  comparison, your idea or Codex's?]
- Codex's: the script and storyboard, the constructed corpus and executed
  retriever, the source check against Lewis et al., Anthropic, AWS and Microsoft,
  the title-premise correction, the native scenes, the speech fixes, and the QC
  above.
