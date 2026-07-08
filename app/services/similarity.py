import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def similarity_score(
    vector_a,
    vector_b
):
    """
    Compute cosine similarity
    between two embeddings.
    """

    a = np.array(vector_a).reshape(1, -1)
    b = np.array(vector_b).reshape(1, -1)

    return float(
        cosine_similarity(a, b)[0][0]
    ) 
