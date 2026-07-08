from app.services.paper_embedding import embed_paper
from app.services.similarity import similarity_score
from app.services.relevance import physics_relevance
from app.logger import logger

import json


def load_profile():

    with open(
        "data/profile.json",
        "r"
    ) as f:

        return json.load(f)



def rank_papers(
    papers,
    top_k=10
):

    profile = load_profile()
    
    if len(profile) == 0:
        logger.warning(
            "Research profile is empty. Cannot rank papers."
        )
        return []

    logger.info(
        "Embedding new papers"
    )


    ranked=[]


    for paper in papers:

        paper = embed_paper(
            paper
        )


        best_score = -1
        closest = None


        for old in profile:

            score = similarity_score(
                paper["embedding"],
                old["embedding"]
            )


            if score > best_score:

                best_score = score
                closest = old["paper"]["title"]


        physics_score = physics_relevance(
            paper
        )


        final_score = (
            0.7 * best_score
            +
            0.3 * (physics_score / 10)
        )


        ranked.append(
            {
                "paper": paper,
                "score": final_score,
                "semantic_score": best_score,
                "physics_score": physics_score,
                "closest_match": closest
            }
        )


    ranked.sort(
        key=lambda x:x["score"],
        reverse=True
    )


    logger.info(
        f"Ranked {len(ranked)} papers"
    )


    return ranked[:top_k] 
