# Frictional log — Explainer: Embeddings + Vector Databases + Semantic Search

## 2026-10-23 — three vectors, one cosine, and captions finished the next morning

- **Drive:** [Drive review folder](https://drive.google.com/drive/folders/1baua7IlhIQ1cUQgkPel5fMejPyXGbG-S) (file link to be added)
- **Report:** [REPORT.md](REPORT.md)

**What I was working on.** The second RAG video: embeddings, vector databases and
semantic search as three different jobs. It covers how a collection and a query
are encoded into compatible representations, how cosine similarity measures the
angle between them, ranking followed by a metadata requirement, approximate search
at scale, why related results can still be wrong, and where RAG fits. Native
3840×2160 on the older Confusion Matrix template, Sanjiv persona, no bottom-right
footer.

**What I tried, and what I expected.**
- I requested it at 23:45 on 23 Oct and approved the plan at 23:55. The worked
  example uses three constructed 2-D vectors against the query (1, 0), executed
  locally in `evidence/example.py`, with a current-version filter.
- The plan targeted about 5–6 minutes. The measured narration came to 5:12.
- [CHECK: what you expected going in, e.g. that following straight on from What
  Is RAG would make this one quick, or that the cosine equation would be the
  hardest part to get right on screen.]

**Where it resisted, and what I did next.**
- **The run stopped after the master was compiled.** The master was compiled at
  00:08 on 24 Oct. I resumed with "continue" at 10:43, and the captions, chapters
  and checksums were written at 10:43–10:44. It most likely stopped at a usage
  limit.
- **The maths had to be provable.** Cosine scores are A = 0.8, B = 0.6 and C = 0.
  Filtering to the current version leaves B, then C. Scaling A doesn't change its
  cosine, and a zero vector is rejected. The structured cosine fraction, norms and
  angle diagram were checked at native 4K.
- **Scope was stated, not implied.** Cosine is not a probability. Equal dimension
  does not mean compatible spaces. The 2-D diagrams are conceptual. HNSW is
  approximate, with no speed or recall figures invented. No embedding model or
  vector database was run.
- **The overview trigger had to be a single token.** The correction now changes
  "words" to "related representations" and holds the final line, "Search finds
  related representations". Narration was unchanged.
- **The renderer needed escalation.** The browser sandbox blocked Remotion
  startup, so the authorized local renderer was retried with elevated permission.
- **Frame review found one collision.** The B10 passage card borders touched, and
  a vertical gap was added and rechecked at full resolution.
- **Captions broke the two-line limit.** Cue grouping was repaired to follow the
  actual two-line wrapping. All 851 narration words are kept.
- **Whitespace vs GATE V.** There were 10 underfill findings across 8 scenes and
  no overlap findings. Each was documented per beat in the beat sheet after
  viewing the frames. No shared validator changed.
- **Audio check limits.** ASR and level checks only, with no direct listening.

**Outcome.** 3840×2160, 24 fps, 5:11.9, 16 beats (11 native teaching, 5 template
bookends). GATE T pass on all 16; GATE V 0 blocker / 0 major (32 samples);
sharpness pass (median Laplacian variance 288.4; lowest B15 at 56%). All 624
timeline samples (32 contact sheets) and 80 beat checkpoints reviewed. Full decode
passed, no black intervals, 598 footer samples clear, master peak 0.6447. 110
caption cues.

**What the AI tools contributed, and what I did with it.**
- Mine: the topic and title, the plan approval, and reviewing the cut. [CHECK:
  was the three-vector cosine example with the current-version filter, or the
  "related can still be wrong" beat, your idea or Codex's?]
- Codex's: the script and storyboard, the constructed vectors and their executed
  checks, the source check against Sentence Transformers, Sentence-BERT and
  Qdrant, the cosine equation, the native scenes, the trigger and caption repairs,
  and the QC above.
