from app.services.scholar import get_profile
from app.services.embeddings import create_embedding
from app.config import settings
from tqdm import tqdm
from pathlib import Path
import json

PROFILE_FILE = Path("data/profile.json")


def build_profile():

    if PROFILE_FILE.exists():

        with open(PROFILE_FILE, "r") as f:
            return json.load(f)
    
    papers = get_profile(
        settings.SCHOLAR_ID
    )

    profile=[]

    for paper in tqdm(papers, desc="Embedding papers"):

        text = (
            paper["title"]
            + "\n"
            + paper["abstract"]
        )

        vector = create_embedding(
            text
        )

        profile.append(
            {
                "paper":paper,
                "embedding":vector
            }
        )


    with open(
        "data/profile.json",
        "w"
    ) as f:

        json.dump(
            profile,
            f
        )


    return profile 
