# What Is RAG and Why Do LLMs Need It? — Narration script

Voice: Kokoro `am_onyx` (local, free). Verbatim from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

## B00 · The Question (17.9s)

Hola. This is Sanjiv. Today we shall discuss what RAG is and why language models use it. A model can write a confident answer without having the document that contains the answer. Let us follow one question from a small product manual into a model’s context, and see where this system can still go wrong.

## B01 · The Big Picture (14.1s)

RAG supplies evidence. The system retrieves relevant material and gives it to a language model while it answers. That can make answers more grounded, but finding a passage and using it correctly are separate problems.

## B02 · Retrieve, Augment, Generate (19.2s)

RAG stands for retrieval augmented generation. Retrieve means finding useful information. Augment means adding that information to the model’s input. Generate means producing an answer using that input. We will follow a common document-based design. The search system and the language model do different jobs, and either part can fail.

## B03 · The Missing Manual (18.3s)

Here is our fictional Atlas lamp manual. It says the lamp runs for eight hours and takes three hours to charge. Our question asks about charging. Those are different facts. A language model’s training is not a dependable lookup table for this particular manual. We need to supply the relevant information before judging its answer.

## B04 · Prepare the Collection (20.0s)

First prepare the collection. Break long documents into useful passages, often called chunks, and retain their source information. Keep the charging sentence with enough surrounding context to identify the product. If a chunk says only three hours, it has lost what those hours describe. The index helps us find passages later; it is separate from the generator’s parameters.

## B05 · Two Ways to Search (19.1s)

Keyword search can match product names and exact terms. Embedding search represents text numerically and can match related meanings even when wording differs. Some systems combine both. Neither similarity nor a keyword match proves that a passage answers the question. These are ways to find candidates, which still need selection and checking.

## B06 · Run a Tiny Retriever (18.7s)

For a transparent example, our tiny Python retriever counts shared query terms and orders the passages. Watch the Atlas battery passage rise above a shipping passage and another lamp’s manual. This is an executed keyword toy, not a production search engine. Its value is that we can inspect exactly why it chose a passage.

## B07 · Build the Context (20.6s)

Now place the selected passage beside the question and an instruction to use the supplied evidence. Keep its source identifier attached. This retrieval step changes the input, not the generator’s weights during the request. A real system might also filter documents or rerank candidates before building this context. Some RAG systems also train their components.

## B08 · An Answer With Support (19.3s)

Our expected answer is that the Atlas lamp takes three hours to charge, supported by passage A one. This is an answer key, not a recorded model response. Follow the link from the claim to the sentence that supports it. A citation is useful because we can inspect that connection. Its presence alone does not establish that the claim is correct.

## B09 · Break the Retrieval (20.5s)

Now remove the battery passage and run the same search. The system can still return something, but the remaining material does not establish the Atlas charging time. The desired behavior is to report insufficient evidence. To diagnose a failure, give the model the correct passage separately. That helps distinguish retrieval trouble from trouble using the evidence.

## B10 · Relevant Can Still Be Old (20.7s)

An old manual may look extremely relevant. In our constructed example, version one says five hours; version two says three. Search similarity cannot decide which policy or product revision applies. Keep versions and update the searchable collection when sources change. RAG can expose newer information, but it does not make an outdated index current automatically.

## B11 · Check Both Halves (19.8s)

Evaluate the whole chain with questions whose supporting passages you know. Check whether retrieval found the needed evidence, then whether the answer used it correctly. Include questions the collection cannot answer and cases with conflicting documents. Inspect citations as well as wording. A fluent response can hide a retrieval miss or an unsupported conclusion.

## B12 · When It Earns Its Place (20.1s)

Language models do not need RAG for every task. It is useful when answers depend on an external collection that is large, changing, or specific to an organization. A short document may fit directly in the prompt. Creative drafting may need no lookup. With private documents, check the user’s access permissions before sending passages to the model.

## B13 · The Verdict (19.5s)

RAG gives a language model access to selected external evidence while it answers. Its strength comes from the complete chain: useful sources, effective retrieval, clear context, and a response that stays supported. Adding a search box is only the beginning. Test what happens when the right evidence is missing, misleading, or out of date.

## B14 · Your Turn (21.8s)

Try this prompt: Build a tiny RAG demonstration from three fictional product passages. Show the retrieved passage, the assembled prompt, and an expected answer with a source ID. Then remove the answer passage and explain the correct failure behavior. Label simulated answers clearly. Check whether each claim has support, whether versions match, and whether missing evidence is admitted. Pause here and try it.

## B15 · Title Outro (5.7s)

What Is RAG and Why Do LLMs Need It? This is Sanjiv.
