# Process notes — What Is RAG and Why Do LLMs Need It?

**Google Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
**Status:** delivered to Drive for review
**Resolution:** 3840×2160, 24 fps · **Runtime:** 4:55.6
**Built:** 19–25 Oct (master built 23 Oct)

Build notes for `what-is-rag`. Append-only going forward.

## Build

- **Toolkit:** brutalist.art free path (Kokoro TTS + Manim + Remotion; no paid APIs).
- **Voice:** Kokoro `am_onyx`, generated and measured first; durations drive the cut.
- **Beats:** 16 — 11 Manim (in `scenes.py`), 5 Remotion.
- **Remotion components reused from the scene library:** `BrutalistHesitantWriter`, `ClaudeComposerAsk`, `ClaudeTitleOutro`, `ClaudeVerdictArtifact`

## Status at build (from STATUS.md)

> Complete — 2026-10-23
>
>
> Final delivery — 2026-10-23
>
> Complete: 16 scenes, 295.583 seconds, 3840×2160 at 24 fps. All 591 half-second timeline samples across 30 contact sheets visually reviewed; no outstanding overlap, clipping or container defects. Full decode passed. Typography PASS; Gate V zero BLOCKER/MAJOR; sharpness PASS (16 beats, median LV 392.1). Audio peak 0.5703, no black intervals, 114 ordered caption cues retaining all narration words. Corner-footer scan reviewed and passed; composer and centered closing handles retained. Speech checked through ASR and signal analysis; direct auditory listening is not claimed. MP4, SRT, chapters, executable companion and SHA256SUMS are in renders/. Nothing published.
