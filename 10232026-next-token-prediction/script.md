# How LLMs Generate Text - Next-Token Prediction — Narration script

Voice: Kokoro `am_onyx` (local, free). Verbatim from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

## B00 · The Question (16.7s)

Hola. This is Sanjiv. Today we shall discuss how large language models generate text through next-token prediction. You see a sentence appear. Underneath, the model repeatedly scores possible continuations. Let us follow one prediction, change the selection rule, and watch a sequence grow.

## B01 · The Big Picture (18.5s)

Text arrives in repeated steps. Each new token depends on the context available so far. The model produces scores; a decoding rule turns those scores into a choice. That choice joins the context, and the process repeats. The distinction between prediction and selection explains why outputs can vary.

## B02 · The Generation Loop (19.0s)

Keep this loop in view. First, encode the prompt as token IDs. Next, run the model on the available context. Use its output to choose a next token. Append that token, then continue. We are following ordinary autoregressive generation; implementation shortcuts can accelerate this process without changing the basic prediction task.

## B03 · Tokens Into Scores (20.5s)

A token can represent a word, part of a word, or punctuation. In a decoder-only Transformer, embeddings and causal attention build contextual representations. The final input position supplies a vector that the output layer maps to vocabulary scores, called logits. A larger logit means a stronger relative preference, before normalization.

## B04 · A Tiny Vocabulary (18.2s)

Our toy vocabulary has just three possible next tokens: tea, coffee, and juice, each including a leading space. We supply their scores as two, one, and zero. These are constructed numbers, not measurements from a language model. Keeping the vocabulary tiny lets us inspect every step of the decoding calculation.

## B05 · Scores Become Probabilities (20.0s)

Softmax turns those relative scores into positive probabilities that add up to one. Exponentiate each score, then divide by the sum of all three exponentials. Tea receives about sixty-six point five percent, coffee twenty-four point five, and juice nine. The distribution describes our supplied scores; it does not certify a correct answer.

## B06 · Greedy or Sampled (18.4s)

Greedy decoding chooses the largest probability, so it picks tea. Sampling instead draws according to the distribution. On this probability strip, a draw of zero point eight falls in the coffee interval. Coffee can therefore be selected even though tea ranks first. The distribution stays the same; the selection rule changes.

## B07 · Append and Predict Again (18.9s)

Now coffee becomes part of the input: I would like coffee. The next prediction is conditioned on this extended context. We must obtain a fresh distribution; reusing the old drink probabilities would be wrong. Ordinary inference changes the context while keeping the learned model weights fixed. Generating a token is not itself a training update.

## B08 · Temperature Changes the Distribution (20.4s)

Temperature rescales logits before softmax. With our fixed scores, lowering temperature to one half concentrates probability on tea. Raising it to two makes the distribution flatter. Positive temperature preserves the ranking of these logits; it changes how strongly sampling favors the leader. Greedy selection is a separate rule, rather than division by zero.

## B09 · Top-p Keeps a Probability Budget (20.6s)

Top-p sampling keeps a high-probability set of candidates. At a threshold of zero point eight, tea alone falls short. Adding coffee takes the cumulative probability above the threshold, so both remain. Juice is excluded. Renormalizing the retained probabilities gives about seventy-three percent for tea and twenty-seven for coffee. Then we sample within that smaller set.

## B10 · Where the Scores Come From (20.5s)

During next-token training, each position is paired with the token that actually followed it in the training text. Cross-entropy penalizes assigning that target too little probability. Backpropagation updates the model parameters. A causal mask prevents later positions from leaking the answer. Training learns the scoring function; generation applies it to a growing context.

## B11 · A Greedy Choice Can Lose (19.7s)

Try a counterexample. The first choice favors A with probability zero point six over B with zero point four. Greedy takes A, then X, producing a path probability of zero point three zero six. But B followed by X has probability zero point three nine six. Choosing the best immediate token can miss the most probable complete sequence.

## B12 · How Generation Stops (18.8s)

The loop needs an exit. Generation may end when an end-of-sequence token is selected, a configured stop condition is met, or a token limit is reached. The tokenizer decodes the generated IDs into readable text. Reaching a length limit can cut an answer short; a stopped stream does not necessarily mean the thought is complete.

## B13 · Test the Decoder (21.9s)

Our runnable example checks the mechanism directly. The probabilities sum to one. Lower temperature increases the leading probability for these scores. Top-p removes juice and renormalizes what remains. Finally, enumerating every path confirms the greedy counterexample. These checks validate our toy decoder arithmetic, not the factual reliability or language quality of an actual model.

## B14 · The Verdict (20.5s)

The model scores continuations. The decoder chooses among them. The chosen token becomes context for the next step. Temperature and candidate filtering alter the sampling distribution; they do not verify the content. Understanding this loop gives you a practical way to explain variation, diagnose repetition, and separate fluent output from checked information.

## B15 · Your Turn (19.0s)

Build a toy decoder with logits two, one, and zero. Compare greedy selection, temperature sampling, and top-p at zero point eight. Show the probabilities and test that they sum to one. Use this prompt with the companion example. Check the retained candidates and reproduce the greedy counterexample before trying a larger vocabulary.

## B16 · How LLMs Generate Text (6.4s)

How LLMs Generate Text. Next-Token Prediction. This is Sanjiv.
