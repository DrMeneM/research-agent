import bibtexparser
from pathlib import Path


def load_publications():

    path = Path(
        "data/publications.bib"
    )

    if not path.exists():
        raise FileNotFoundError(
            "data/publications.bib not found"
        )

    with open(
        path,
        encoding="utf-8"
    ) as f:

        database = bibtexparser.load(
            f
        )

    papers = []

    for entry in database.entries:

        papers.append(
            {
                "title": entry.get(
                    "title",
                    ""
                ),

                "abstract": entry.get(
                    "abstract",
                    ""
                ),

                "authors": entry.get(
                    "author",
                    ""
                ),

                "year": entry.get(
                    "year",
                    ""
                )
            }
        )

    return papers 
