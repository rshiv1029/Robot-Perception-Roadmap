def add(u, v):
    if len(u) != len(v):
        raise ValueError(f"length mismatch: {len(u)} vs {len(v)}")
    return [a + b for a, b in zip(u, v)]

def scale(c, v):
    return [c * a for a in v]

def lin_comb(coeffs, vectors):
    if len(coeffs) != len(vectors):
        raise ValueError(f"length mismatch: {len(coeffs)} vs {len(vectors)}")
    if not vectors:
        raise ValueError("need at least one vector")
    total = [0] * len(vectors[0])
    for c, v in zip(coeffs, vectors):
        total = add(total, scale(c, v))
    return total