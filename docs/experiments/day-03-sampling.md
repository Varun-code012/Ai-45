# Day 3: Temperature and sampling

## Part 1: softmax with temperature (from scratch)

Script: `week-01-llm-fundamentals/sampling_lab.py`. Logits used: `[2.0, 1.0, 0.1]`.

| Temperature | Probabilities (rounded to 3 decimals) |
|---|---|
| 0 | [1.0, 0.0, 0.0] (special case: top logit gets 1.0) |
| 0.5 | [0.864, 0.117, 0.019] |
| 1.0 | [0.659, 0.242, 0.099] |
| 2.0 | [0.502, 0.304, 0.194] |

## Part 2: sampling 1,000 draws

Labels A, B, C map to the three probabilities above. No random seed was set, so a rerun gives slightly different counts.

| Temperature | A | B | C | My prediction |
|---|---|---|---|---|
| 0 | 1000 | 0 | 0 | none |
| 0.5 | 878 | 104 | 18 | none |
| 1.0 | 655 | 252 | 93 | none |
| 2.0 | 493 | 300 | 207 | none |

## Part 3: real API experiment

- **Model:** `openai/gpt-oss-20b` (Groq)
- **Settings:** `max_completion_tokens=300`, `reasoning_effort="low"`, temperature as listed, 3 runs per temperature, run twice (two batches)
- **Prompt:** "Suggest a name for a coffee shop. Reply with just the name."

| Temperature | Batch 1 (runs 1, 2, 3) | Batch 2 (runs 1, 2, 3) |
|---|---|---|
| 0 | Bean & Bloom, Bean & Bloom, Bean & Bloom | Bean & Bloom, Bean & Bloom, Bean & Bloom |
| 0.7 | Brew & Bookmark, Bean & Bloom, Bean & Hearth | Bean & Hearth, Bean & Bliss, Brew & Beanique |
| 1.5 | Brew & Soothe, Bean & Bloom, Espresso Haven | Caffeine & Canvas, Morning Muse Café, Brewed Awakening |

**My prediction before running:** identical names at T=0.

## Part 4: token cap experiment

Same model and prompt, `max_completion_tokens=20`, `reasoning_effort="low"`, no temperature set.

| Field | Result |
|---|---|
| `finish_reason` | `length` |
| `content` | `'Bean & Brew'` |
| `completion_tokens` | 20 |
| `reasoning_tokens` | 9 |

**My prediction before running:** the reply would be cut off.

## What the experiments show

In my sampling test, the top token's share of 1,000 draws fell from 100% at T=0 to 87.8% at T=0.5, 65.5% at T=1.0, and 49.3% at T=2.0, while the least likely token (C) rose from 0 to 18, 93, and 207 draws, so raising temperature moves probability to unlikely tokens without changing which token is favored.

In the API runs, all 6 calls at T=0 returned "Bean & Bloom", while every group of three at T=0.7 and T=1.5 produced three different names, but with only 3 runs per setting and a model that reasons before answering, this shows a pattern and doesn't prove it.

With `max_completion_tokens=20`, the reply "Bean & Brew" looked complete but `finish_reason` was `length`, and 9 of the 20 tokens went to reasoning, so a real application should check `finish_reason` and not judge by how the text looks.

## Limitations

- Only 3 runs per setting per batch, so the API results are small samples.
- The model reasons before answering, so I can't tell whether variation comes from the reasoning, the final name, or both.
- No seed was set in either experiment, so exact outputs won't reproduce.