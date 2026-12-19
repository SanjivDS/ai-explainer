# Fine-Tuning vs Prompt Engineering vs In-Context Learning — Narration script

Voice: Kokoro `am_onyx` (local, free). Verbatim from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

## B00 · The Question (18.7s)

Bonjour. This is Sanjiv. Today we shall discuss fine-tuning, prompt engineering, and in-context learning. They can all change how a language model behaves, but they do not change the same thing. Let us route one support ticket three ways, follow what changes inside the system, and decide what evidence would justify each approach.

## B01 · The Big Picture (16.6s)

Adaptation changes context or trained parameters. Instructions and examples guide the model through its input. Fine-tuning trains a lasting parameter change. These approaches can work together, so the useful question is what your task needs and how you will test it.

## B02 · Two Places to Change Behavior (20.8s)

Start with two places to intervene. In the top lane, change the information supplied to a model whose parameters stay fixed during the request. In the bottom lane, run training to change parameters, then use the saved model. Prompt engineering is the practice of designing inputs. Few-shot in-context learning uses demonstrations inside those inputs. The categories overlap.

## B03 · One Task, One Answer Key (19.0s)

Our task is support-ticket routing. Money issues go to billing. Sign-in issues go to access. The ticket says, I was charged twice. Under this invented policy, the expected label is billing. That is an answer key, not a recorded model response. Keeping the task fixed lets us compare adaptation methods without pretending we have measured a winner.

## B04 · Prompt Engineering: State the Rule (19.4s)

First, make the instruction precise. Classify the ticket as billing or access. Define what each label means. Ask for exactly one label, then provide the ticket. We have changed the input, not trained the network. This version has no worked examples, so it is a zero-shot prompt. Clear instructions create a testable baseline; they do not guarantee correct answers.

## B05 · In-Context Learning: Show the Pattern (19.4s)

Now add demonstrations before the new ticket. I need a refund maps to billing. I cannot sign in maps to access. The model can use those pairs to infer the intended pattern while processing this request. This is the few-shot form of in-context learning. Selecting those examples is also prompt engineering. We have added context, not a gradient update.

## B06 · What Learning Means Here (22.8s)

The word learning can be misleading here. The examples influence internal activations and predictions, while the trained parameters remain unchanged during ordinary inference. Remove the examples from a later request, and that request no longer contains their guidance. An application might store and resend them, but storage is separate from training. Terminology varies; here we focus on learning a task from demonstrations in context.

## B07 · Fine-Tuning: Train on Examples (21.8s)

For fine-tuning, start with an already trained model and continue training on task data. In supervised fine-tuning, examples supply target responses. A loss measures how the predictions disagree with those targets, and an optimizer updates trainable parameters. Save the result, and later requests can use that adapted model. The training examples need not be pasted into every inference prompt.

## B08 · One Update You Can Calculate (21.6s)

Here is a tiny calculation that makes a parameter update visible. This is a toy binary classifier, not a language model. Its weight starts at zero point four. One gradient step raises the target probability from about sixty percent to about sixty-five percent. The loss on this example falls. That demonstrates an update, not generalization: success on unseen tickets still needs testing.

## B09 · Fine-Tuning Can Train an Adapter (21.6s)

Fine-tuning does not always update every original weight. With LoRA, the base weights remain frozen while smaller update matrices are trained. The adapter and base together define the adapted behavior. So frozen base weights alone do not prove that no training happened. Ask whether any parameters were optimized. Ordinary text prompting and training a parameterized adapter are different operations.

## B10 · Combine the Methods (21.8s)

A fine-tuned model still receives a prompt. That prompt can still define the task, constrain the response, and include examples. You might train recurring behavior into an adapter, then supply request-specific instructions at inference time. These are compatible choices. The training change persists in the saved parameters; the particular instructions and demonstrations apply when they are present in the input.

## B11 · A Conflicting Demonstration (21.6s)

Now stress-test the setup. The written rule says refunds belong to billing, but one demonstration labels a refund as access. The prompt sends conflicting signals. Which signal will dominate is something to measure, not assume. Even with consistent labels, example order can affect results. More examples are not automatically better; check their correctness, coverage, and sensitivity to rearrangement.

## B12 · Compare on Unseen Tickets (22.8s)

Build the comparison before choosing a winner. Use training data for fine-tuning and demonstration selection, development data to refine the setup, and a held-out test set for the final comparison. Use the same test tickets and label policy. Measure label accuracy, valid output format, latency, and token use. Keep the underlying model comparable, record decoding settings, and repeat randomized runs when needed.

## B13 · Choose Based on the Failure (21.5s)

Choose based on the failure you observe. If the task is underspecified, improve the instructions. If examples communicate the pattern better, test a few-shot prompt. If a recurring task still misses your targets and you have suitable training data, evaluate fine-tuning. Include the work of maintaining data, training, and serving. There is no universal accuracy or cost ranking across these approaches.

## B14 · The Verdict (20.0s)

The distinction is now concrete. Prompt engineering designs the input. Few-shot in-context learning provides demonstrations within that input. Fine-tuning optimizes trainable parameters and saves the adaptation. You can combine all three. Start with a clear task and an evaluation, then choose the smallest intervention that actually meets your requirements.

## B15 · Your Turn (21.5s)

Build a ticket-routing comparison with an instruction-only prompt, a two-example prompt, and a supervised fine-tuning plan. Use the same labels. Propose a held-out evaluation and do not invent scores. That is your prompt. Check that the examples follow the written policy, the test cases stay separate, and the fine-tuning plan specifies the parameters to train. Then try the comparison on your own task.

## B16 · Fine-Tuning vs Prompt Engineering vs In-Context Learning (8.0s)

Fine-tuning versus prompt engineering versus in-context learning. This is Sanjiv. Thanks for watching.
