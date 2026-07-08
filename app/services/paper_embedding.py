from app.services.embeddings import create_embedding


def embed_paper(paper):

    text = (
        paper["title"]
        + "\n"
        + paper.get("abstract", "")
    )

    paper["embedding"] = create_embedding(
        text
    )

    return paper 
