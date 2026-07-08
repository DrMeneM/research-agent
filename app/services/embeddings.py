from sentence_transformers import SentenceTransformer


model = SentenceTransformer(
    "allenai/specter"
)


def create_embedding(text):

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()