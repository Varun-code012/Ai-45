# Day 3: Temperature and sampling

- The model outputs a raw score (logit) for every token. Softmax turns scores into probabilities that sum to 1. Then one token is chosen.
- Temperature divides the logits before softmax: T<1 sharpens (top token dominates), T>1 flattens (unlikely tokens get a chance). The formula divides by zero at T=0, so T=0 is special-cased to greedy (top token = 1.0).
- Halving T squares the odds between the top two tokens (ratio = e^(gap/T)).
- Temperature changes how a token is picked, not what the model knows. T=0 does not mean true or hallucination-free.
- Sampling is random: counts approximate the probabilities but never match exactly. More draws give a clearer picture; one answer tells you almost nothing.
- My results: top-token share of 1,000 draws was 100%, 87.8%, 65.5%, 49.3% at T = 0, 0.5, 1.0, 2.0.
- Groq API: temperature range is 0 to 2; top_p is an alternative (change temperature or top_p, not both); seed gives best-effort determinism only.
- max_completion_tokens is a hard cap. Check finish_reason: 'length' means cut off, even if the text looks complete. For a reasoning model, thinking tokens share the budget (9 of 20 in my test).
- My API runs: T=0 gave "Bean & Bloom" 6 of 6; T=0.7 and T=1.5 gave different names each time. Three runs per setting is a small sample: a pattern, not proof.
- When new data weakens an earlier interpretation, update the interpretation.
- Coding: `return` hands a value back, `print` shows it. List comprehensions apply an operation to every item. Print each stage to debug in layers. When copying a script, delete the parts you don't need (a stray call wasted 1,853 tokens).
- Real softmax subtracts the largest logit first, because exp(1000) overflows.