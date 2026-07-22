from app.database import init_database, update_status, save_paper
from app.logger import logger

from app.config import settings

from app.agents.profile import build_profile
from app.agents.discovery import discover
from app.agents.ranking import rank_papers
from app.agents.analyzer import analyze_paper

from app.notifications.formatter import format_report
from app.notifications.sender import send_message


def run():

    logger.info("Starting research agent")

    init_database()

    logger.info("Database initialized")

    profile = build_profile()

    papers = discover()

    logger.info(f"Discovered {len(papers)} new papers")

    if not papers:
        logger.info("No new papers found")
        return


    # Rank all discovered papers
    ranked = rank_papers(papers,top_k=len(papers))

    for item in ranked[:10]:
        logger.info(
            f"{item['score']:.3f} - {item['paper']['title']}"
        )

    # Keep only papers above relevance threshold
    filtered = [
        item
        for item in ranked
        if item["score"] >= settings.MIN_RELEVANCE_SCORE
    ]


    logger.info(
        f"{len(filtered)} papers above relevance threshold"
    )


    # Store all relevant papers
    for item in filtered:

        paper = item["paper"]

        paper["relevance_score"] = item["score"]

        save_paper(paper,analysis=None)


    # Analyze only the best 5 papers
    analyses = []

    for item in filtered[:settings.ANALYSIS_LIMIT]:

        paper = item["paper"]

        paper["relevance_score"] = item["score"]

        analysis = analyze_paper(paper)


        # update existing entry with analysis
        save_paper(paper,analysis)


        analyses.append(
            {
                "paper": paper,
                "analysis": analysis
            }
        )


    if analyses:

        messages = format_report(analyses)

        logger.info(
            f"Number of Telegram messages generated: {len(messages)}"
        )


        for i, message in enumerate(messages):

            logger.info(
                f"Telegram message {i+1} length: {len(message)}"
            )


        for message in messages:
            send_message(message)


        # Mark only analyzed/sent papers
        for item in filtered[:5]:

            update_status(
                item["paper"]["arxiv_id"],
                "sent"
            )


    logger.info(f"Loaded {len(profile)} papers")
    logger.info("Research agent finished")