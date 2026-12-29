
import numpy as np


def softmax(x):
    shifted = x - np.max(x, axis=-1, keepdims=True)
    exp_x = np.exp(shifted)

    return exp_x / np.sum(
        exp_x, axis=-1, keepdims=True
    )


def self_attention(Q, K, V, causal=False):
    d_k = K.shape[-1]

    scores = (Q @ K.T) / np.sqrt(d_k)

    if causal:
        mask = np.triu(
            np.ones(scores.shape, dtype=bool),
            k=1
        )
        scores = np.where(mask, -np.inf, scores)

    weights = softmax(scores)

    output = weights @ V

    return output, weights


Q = np.array([
    [1.0, 0.0],
    [0.0, 1.0]
])

K = Q.copy()

V = np.array([
    [10.0, 0.0],
    [0.0, 20.0]
])

output, weights = self_attention(Q, K, V)

print("Attention weights:")
print(weights)

print("Attention output:")
print(output)
