# Process notes — Fine-Tuning vs Prompt Engineering vs In-Context Learning

**Google Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
**Status:** delivered to Drive for review
**Resolution:** 3840×2160, 24 fps · **Runtime:** 5:39.5
**Built:** 19–25 Oct (master built 23 Oct)

Build notes for `fine-tuning-prompt-engineering-in-context-learning`. Append-only going forward.

## Build

- **Toolkit:** brutalist.art free path (Kokoro TTS + Manim + Remotion; no paid APIs).
- **Voice:** Kokoro `am_onyx`, generated and measured first; durations drive the cut.
- **Beats:** 17 — 12 Manim (in `scenes.py`), 5 Remotion.
- **Remotion components reused from the scene library:** `BrutalistHesitantWriter`, `ClaudeComposerAsk`, `ClaudeTitleOutro`, `ClaudeVerdictArtifact`

## Status at build (from STATUS.md)

> Complete — 2026-10-23
>
> Approved production completed: 17 scenes, 339.458 seconds, native 3840×2160 at 24 fps. MP4, 128-cue SRT, chapters and executable companion are in renders/. Nothing published.
