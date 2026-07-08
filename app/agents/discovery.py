from app.services.arxiv import search_arxiv
from app.logger import logger
from app.database import paper_exists

SEARCH_TERMS = [
    "moiré exciton",
    "twisted bilayer",
    "van der Waals heterostructure",
    "2D materials excitons",
    "ultrafast spectroscopy",
    "photoemission microscopy",
]


def discover():

    all_papers = []

    for term in SEARCH_TERMS:

        logger.info(f"Searching arXiv: {term}")

        papers = search_arxiv(term,max_results=10)
        all_papers.extend(papers)


    # remove duplicates

    unique = {}

    for p in all_papers:

        unique[p["title"]] = p


    logger.info( f"Found {len(unique)} papers")

    return list(
        unique.values()
    ) 
