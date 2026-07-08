from scholarly import scholarly
from app.logger import logger
from loguru import logger

from app.services.bibtex import load_publications


def get_profile(scholar_id):

    logger.info(
        "Trying Google Scholar"
    )

    try:
        scholar_id = "DV0vfu4AAAAJ"

        author = scholarly.search_author_id(
            scholar_id
        )

        author = scholarly.fill(
            author
        )

        publications = []

        for pub in author.get(
            "publications",
            []
        ):

            try:

                filled = scholarly.fill(
                    pub
                )

                bib = filled.get(
                    "bib",
                    {}
                )

                publications.append(
                    {
                        "title": bib.get(
                            "title",
                            ""
                        ),

                        "abstract": bib.get(
                            "abstract",
                            ""
                        ),

                        "authors": bib.get(
                            "author",
                            ""
                        ),

                        "year": bib.get(
                            "year",
                            ""
                        )
                    }
                )

            except Exception as e:

                logger.warning(
                    f"Skipping Scholar paper: {e}"
                )


        if len(publications) > 0:

            logger.info(
                f"Google Scholar returned {len(publications)} publications"
            )

            return publications


        else:

            raise Exception(
                "Google Scholar returned no publications"
            )


    except Exception as e:

        logger.warning(
            f"Google Scholar failed: {e}"
        )

        logger.info(
            "Using BibTeX fallback"
        )


        publications = load_publications()


        logger.info(
            f"Loaded {len(publications)} publications from BibTeX"
        )


        return publications