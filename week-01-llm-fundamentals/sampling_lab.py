import math
import random
from collections import Counter


def softmax_with_temperature(logits, temperature):
    if temperature == 0:
        max_logit = max(logits)
        zeros = [0.0] * len(logits)
        zeros[logits.index(max_logit)] = 1.0
        return zeros
    
    scaled_logits = [logit/temperature for logit in logits]
    exps = [math.exp(logit) for logit in scaled_logits]
    total = sum(exps)
    probs = [exp/total for exp in exps]
    
    return probs

labels = ["A", "B", "C"]
for t in [0, 0.5, 1.0, 2.0]:
    probs = softmax_with_temperature([2.0, 1.0, 0.1], t)
    draws = random.choices(labels, weights = probs, k=1000)
    counts = Counter(draws)
    print(t, counts["A"], counts["B"], counts["C"])

    

