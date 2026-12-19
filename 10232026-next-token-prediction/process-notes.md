# Process notes — How LLMs Generate Text - Next-Token Prediction

**Google Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
**Status:** delivered to Drive for review
**Resolution:** 3840×2160, 24 fps · **Runtime:** 5:18.3
**Built:** 19–25 Oct (master built 22 Oct)

Build notes for `next-token-prediction`. Append-only going forward.

## Build

- **Toolkit:** brutalist.art free path (Kokoro TTS + Manim + Remotion; no paid APIs).
- **Voice:** Kokoro `am_onyx`, generated and measured first; durations drive the cut.
- **Beats:** 17 — 12 Manim (in `scenes.py`), 5 Remotion.
- **Remotion components reused from the scene library:** `BrutalistHesitantWriter`, `ClaudeComposerAsk`, `ClaudeTitleOutro`, `ClaudeVerdictArtifact`

## Status at build (from STATUS.md)

> Production complete
>
> Final master: renders/next-token-prediction.mp4 — 3840×2160, 24 fps, 318.333 seconds. Sidecar captions: 118 ordered cues.
>
> All 17 scenes rendered. Typography and visual gates PASS. Full master decode, audio peak, black-frame and caption checks PASS. All 637 half-second timeline samples visually reviewed across 32 contact sheets; no outstanding overlap defects. Corner footer scan: 623 samples, no footer ink. Sanjiv intro and centered closing handle retained. Nothing published.
>
> Audio checked through ASR and signal measurements; direct listening review is not claimed. See _qc/REVIEW-NOTES.md for repairs and intentional progressive-reveal whitespace.
>
> Sharpness gate PASS: all 17 beats, median Laplacian variance 314.9.
