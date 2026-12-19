# RAG Pipeline - Chunking → Retrieval → Context → Generation — Narration script

Voice: Kokoro `am_onyx` (local, free). Verbatim from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

## B00 · One Question, Four Stages (18.6s)

Namaste. This is Sanjiv. Today we shall discuss the RAG pipeline: chunking, retrieval, context, and generation. A useful answer depends on what survives each handoff. Let us follow one question through a fictional product manual, inspect the actual prompt we assemble, and break the pipeline to see where the answer can fail.

## B01 · The Big Picture (16.1s)

RAG retrieves evidence and supplies it to a model while it answers. The important question is what reaches the model: a useful passage, a fragment missing its condition, or irrelevant text that merely looks related. Each stage needs its own check.

## B02 · Preparation and Question Time (20.9s)

First, distinguish preparation from question time. We parse documents, create chunks, and build a searchable index before questions arrive, then update it when sources change. At question time, we retrieve candidates, assemble selected evidence into context, and generate an answer. Chunking belongs to preparation, although a system can also fetch neighboring material during retrieval.

## B03 · The Source and the Question (18.3s)

Our fictional Atlas manual says: To reset Atlas, hold its button for ten seconds. This works only in offline mode and preserves saved settings. The question asks whether an offline reset loses those settings. A good answer needs the product, the action, and the condition together. The word preserves carries the crucial consequence.

## B04 · Chunking Can Break the Meaning (20.3s)

Suppose a sentence splitter separates those two sentences. The first chunk explains the button action but loses the offline condition and the settings guarantee. The second starts with this, whose reference is now outside the chunk. Both fragments contain useful words. Neither is as self-contained as the original passage, and retrieving just one can leave the answer incomplete.

## B05 · Preserve the Unit of Meaning (20.2s)

For this short passage, keep the two sentences together and retain the section heading and source identifier. Longer documents may need bounded chunks, overlap, or neighboring passages. Overlap can preserve boundary context, but also repeats text. Choose a strategy that respects the document structure and test whether the resulting chunks support your actual questions.

## B06 · Index and Retrieve (20.2s)

An index makes chunks searchable. Retrieval can use lexical matching, dense embeddings, or a combination. Metadata can restrict results to the right product, version, and authorized sources. The result is a candidate list, not a finished answer. A reranker can inspect query and passage pairs more closely before we decide which candidates to send onward.

## B07 · A Retriever We Can Inspect (22.7s)

Our Python demonstration counts four selected query terms: Atlas, reset, offline, and settings. With the bad split, each sentence scores two, and an identifier tie-break selects the first. Keeping the passage together produces four matches. After filtering to Atlas, the update passage scores one. This transparent toy demonstrates the handoff; it is not an embedding retriever or a production relevance model.

## B08 · Candidates Are Not Yet Context (21.2s)

Retrieval and context selection are different decisions. A larger candidate pool gives the next stage options, but sending every candidate can add duplicates and distractions. In this tiny example, we select the highest ranked eligible passage. In a larger system, test reranking, deduplication, and evidence coverage while staying within the model’s input and output budget.

## B09 · Assemble the Actual Prompt (22.3s)

Now inspect what the model would receive. Instructions ask it to answer from evidence, cite source identifiers, and acknowledge insufficient support. The evidence section contains passage A1, with its product, version, and reset text. The question follows separately. Our script actually assembles this prompt. Keeping the sections distinct helps us inspect the handoff; formatting alone does not guarantee compliance.

## B10 · Spend Context Carefully (19.9s)

The context window is a capacity limit, not a promise that every supplied detail will be used well. Reserve room for the answer and avoid filling the input with repeated or weakly relevant passages. Research has found position effects in long contexts. Test your own model and questions rather than assuming one ordering or one chunk size always wins.

## B11 · Generate, Then Check the Claim (20.3s)

A language model generates its response from the assembled input. Our displayed answer is an authored target, not a model run: Yes, in offline mode, hold the Atlas button for ten seconds; the reset preserves saved settings. The citation points to A1. Check that the cited passage supports the condition and consequence, rather than merely mentioning the product.

## B12 · Remove the Evidence (22.0s)

Now remove A1 and rerun the same code. Retrieval still returns the Atlas update passage, but that passage does not answer the reset question. Our expected behavior is to acknowledge insufficient evidence. A nonempty search result is not enough. This test exposes an important failure: the pipeline can continue successfully as software while having no basis for the requested answer.

## B13 · Locate the Failing Stage (20.5s)

Debug the stages separately. Did chunking preserve the needed fact and its condition? Did retrieval find that chunk? Did context assembly keep it? Did generation use it correctly? As a diagnostic, supply the correct passage directly. If the answer still fails, investigate the prompt or generation stage. If it improves, investigate the earlier retrieval and selection decisions.

## B14 · The Verdict (19.2s)

A RAG pipeline is a chain of evidence handoffs. Chunking preserves meaning, retrieval finds candidates, context assembly selects what the model can use, and generation turns that input into an answer. Evaluate the whole chain, including missing evidence, and keep enough trace information to discover where a useful fact was lost.

## B15 · Your Turn (22.0s)

Try this prompt: Build a tiny RAG pipeline from a fictional two-sentence manual. Compare sentence splitting with a chunk that keeps the condition. Show retrieved IDs and the assembled prompt. Then remove the answer passage and describe the expected failure behavior. Label authored answers clearly. Check whether the condition survives, whether citations trace to evidence, and whether missing support is admitted.

## B16 · RAG Pipeline (9.5s)

This is Sanjiv. Chunking, retrieval, context, and generation: follow the evidence through every stage, then check the answer it supports.
