import numpy as np

def cosine_similarity(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        raise ValueError("Vectors must be nonzero")

    return np.dot(a, b) / denominator


a = [1, 2, 3]
b = [2, 4, 6]

print(cosine_similarity(a, b))