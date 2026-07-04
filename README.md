# DeepEval Testing Playground

A hands-on playground for learning [DeepEval](https://github.com/confident-ai/deepeval), the open-source LLM evaluation framework. Covers single-turn correctness scoring, multi-turn conversation evaluation, RAG metrics, and dataset-driven evaluation using Google Gemini as the judge model.

## Steps I Did

- Scaffolded the project with `uv` and added `deepeval` and `google-genai` as dependencies
- Configured DeepEval to use Google Gemini instead of the default OpenAI judge model, via `GOOGLE_API_KEY`, `USE_GEMINI_MODEL`, and `GEMINI_MODEL_NAME` in `.env`
- Built `test_1_simple.py`: a `GEval` metric with custom `criteria`, `evaluation_params`, and a `threshold` to score answer correctness
- Built `test_2_convo.py`: a `ConversationalGEval` metric with `TurnParams` to score professionalism across multi-turn conversations
- Built `test_3_RAG.py`: an `AnswerRelevancyMetric` to check whether a RAG-style answer stays on-topic relative to the question
- Built `test_4_golden.py`: an `EvaluationDataset` of `Golden`s (ground-truth input/expected_output pairs), dynamically turned into `LLMTestCase`s by running each input through a stand-in "LLM" function before evaluation

## What I Learned

- `evaluation_params` tells `GEval` which fields of an `LLMTestCase` (or which `TurnParams` of a conversation) the judge LLM is actually shown. It's not automatic
- `threshold` is the pass/fail cutoff on the metric's 0–1 score, not a strictness setting on the judge itself
- The `Golden` → `EvaluationDataset` → `LLMTestCase` pattern separates ground-truth data from generation, so re-evaluating after a prompt/model change just means re-running the inference step
