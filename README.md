# Ai-45

## Day 1

My script loads my Groq API key from a `.env` file, which authenticates the request, and sends a model name plus a `messages` list (each item has a `role` and `content`) to Groq's API. The model splits the text into tokens, then predicts one token at a time, appending each to the input, until it emits a stop token, so the reply is a plausible continuation rather than a looked-up fact. The response comes back as an object where the reply text is at `response.choices[0].message.content` and the token counts are in `response.usage`; in my first test, a short prompt used 78 prompt tokens and produced 1,737 completion tokens.

## Day 2

- Learned: BPE builds a fixed vocabulary of subword chunks; the model works on token IDs; spaces are part of a token; cost per character varies with content; counts are tokenizer-specific
- Built: tokenize_lab.py, docs/experiments/day-02-tokens.md (11+ rows, predictions vs results), tiktoken added to requirements.txt
- Can explain independently: why " hello" and "hello" differ; how I fixed my Kannada comparison (period inflated it from 7 to 8)
- Still unclear: why other languages cost more (bytes vs how frequent the text was in the tokenizer's training data); why "strawberry" trips models; Day 1 Q3/Q4
- Not done: loop refactor of tokenize_lab.py; token_vs_api.py overhead test (stretch)
- Revisit: all open questions at the end of Day 3
- Next: Day 3, temperature and sampling

## Day 3 

- Learned: logits → softmax → probabilities → one token chosen; temperature divides logits before softmax; top_p, seed, and max_completion_tokens; finish_reason shows truncation
- Built: sampling_lab.py (softmax from scratch, T=0 special case, 1,000-draw sampler), temperature_lab.py (18 API calls + cap test), docs/experiments/day-03-sampling.md
- Can explain independently: the four softmax steps by hand and in code; why T=0 needs a special case; that sampled counts approximate the probabilities but never match exactly; return vs print
- Still unclear: Day 3 knowledge check not attempted; Day 1 and Day 2 carry-over questions still open
- Not done: top_p stretch; tiktoken check of "Bean & Brew"; token_vs_api.py overhead test; loop refactor of tokenize_lab.py
- Revisit: all pending questions at the start of Day 4
- Next: Day 4, context windows and attention (intuition level)