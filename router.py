import numpy as np
from embed import embed

# Define routes
ROUTES = {
    "coding": ["write code", "debug", "function", "python"],
    "writing": ["blog", "essay", "summarize", "story"],
    "math": ["calculate", "equation", "integral", "solve"],
}

THRESHOLD = 0.75


def cosine_sim(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def route_query(query):
    query_emb = embed(query)

    best_route = None
    best_score = -1

    for route, examples in ROUTES.items():
        for ex in examples:
            score = cosine_sim(query_emb, embed(ex))
            if score > best_score:
                best_score = score
                best_route = route

    if best_score < THRESHOLD:
        return "clarify", best_score

    return best_route, best_score