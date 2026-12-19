# Embeddings + Vector Databases + Semantic Search — Narration script

Voice: Kokoro `am_onyx` (local, free). Verbatim from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

## B00 · The Search (17.9s)

Ciao. This is Sanjiv. Today we shall discuss embeddings, vector databases, and semantic search. You ask how to recover your account. A useful document might say reset your password. How does search connect those different words? Let us follow the numbers, build a tiny searchable collection, and see where similarity can mislead us.

## B01 · The Big Picture (15.9s)

Semantic search compares learned representations of text. An embedding model creates the vectors. A database stores and searches them. The resulting ranking gives us candidates to inspect, rather than a guarantee that the first result answers the question.

## B02 · Three Different Jobs (20.4s)

Keep three jobs separate. An embedding is a list of numbers representing an input. A vector database manages those lists alongside identifiers and metadata. Semantic search uses a suitable representation and a similarity measure to retrieve related material. The database does not automatically give an arbitrary list of numbers a useful meaning.

## B03 · A Learned Representation (20.6s)

An embedding model learns patterns from training examples. Its coordinates work together to represent text; individual dimensions usually do not have neat labels such as password or account. A two dimensional picture helps us imagine nearby items, but real embeddings can have many more dimensions. The picture is a teaching diagram, not a faithful map of every relationship.

## B04 · Build the Collection (18.7s)

For a help center, we might store passages rather than whole manuals. Each record keeps a passage identifier, its text or a pointer to it, its embedding, and metadata such as product and version. Splitting should preserve enough context to answer a question. An isolated sentence can lose the condition that makes an instruction correct.

## B05 · Encode the Query (20.3s)

At search time, encode the question into a space compatible with the stored documents. Follow the model’s intended query and document setup; some models use different prompts or encoding paths. Equal vector length alone does not establish compatibility. Changing the embedding model generally means rebuilding the stored embeddings before comparing them with new query vectors.

## B06 · Measure the Angle (20.3s)

One common comparison is cosine similarity. It divides the dot product by the product of the two vector lengths, measuring alignment rather than raw magnitude. For unit length vectors, the dot product already equals cosine similarity. A high score means strong alignment under this representation. It is not a probability that the document is correct.

## B07 · A Tiny Executable Example (21.0s)

Let us use deliberately constructed vectors so the arithmetic stays visible. Our query is one, zero. Document A is zero point eight, zero point six. Document B reverses those coordinates. Document C points straight up. All four vectors have unit length. Our executed Python example therefore gives cosine scores of zero point eight, zero point six, and zero.

## B08 · Rank, Then Apply the Requirement (19.2s)

Without a filter, A ranks first. Now suppose A belongs to the old product version, while B and C belong to the current version. Requiring the current version removes A from the eligible set, so B becomes the highest scoring eligible result. This demonstrates a ranking rule, not a claim that these invented vectors understand the document text.

## B09 · Search at Scale (22.1s)

Our tiny collection can score every eligible vector. At larger scale, an approximate nearest neighbor index can search a smaller part of the collection. HNSW is one common approach, organizing vectors in a navigable graph. Approximation trades some retrieval accuracy for efficiency. Compare its results with an exact baseline when deciding whether the tradeoff fits your application.

## B10 · Related Can Still Be Wrong (21.3s)

Here is the failure case. Two passages can discuss the same action while making opposite claims: resetting your password unlocks access, and resetting your password does not unlock access. Topic similarity alone cannot settle that difference. A stale policy can also sound highly relevant. Inspect the retrieved text and its conditions; do not treat the nearest neighbor as verified evidence.

## B11 · Improve the Candidate List (21.6s)

Exact identifiers, such as an error code, also matter. A hybrid system can combine lexical and vector retrieval. A reranker can then examine the query together with each candidate more closely. Evaluate the final ordering on representative questions with judged relevant documents. More candidates, a different embedding, and a reranker are design choices to test, not automatic improvements.

## B12 · Where RAG Fits (19.0s)

Semantic search can stop at a useful list of documents. In a RAG system, selected passages become context for a language model that writes an answer. The retrieval stage and the generation stage remain separate. Better search can provide better evidence, but the generated answer still needs to use that evidence accurately.

## B13 · The Verdict (20.5s)

Embeddings provide a representation. Vector databases make that representation searchable. Semantic search succeeds when the retrieved material serves the actual question, including its product, version, and conditions. Start with a small exact baseline, inspect failures, and add indexing or reranking when the measured benefit earns the extra complexity.

## B14 · Your Turn (20.3s)

Your turn. Try this prompt: Build a tiny cosine search with query one, zero and documents A, zero point eight, zero point six; B, zero point six, zero point eight; and C, zero, one. Mark A old and B and C current. Rank all documents, then rank only current documents. Explain why the scores do not prove semantic relevance. Check the arithmetic, the filter, and the explanation.

## B15 · Embeddings to Search (12.3s)

This is Sanjiv. Represent the text, retrieve useful candidates, and check whether they answer the question. That is the connection between embeddings, vector databases, and semantic search.
