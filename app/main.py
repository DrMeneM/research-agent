from app.database import init_database, update_status, save_paper
from app.logger import logger
from app.agents.profile import build_profile
from app.agents.discovery import discover
from app.agents.ranking import rank_papers
from app.agents.analyzer import analyze_paper
from app.notifications.formatter import format_report
from app.notifications.telegram import send_message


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

    ranked = rank_papers(
        papers,
        top_k=10
    )

    analyses = []

    for item in ranked[:5]:

        paper = item["paper"]

        analysis = analyze_paper(paper)

        save_paper(
            paper,
            analysis
        )

        analyses.append(
            {
                "paper": paper,
                "analysis": analysis
            }
        )


    messages = format_report(analyses)
    
    logger.info(f"Number of Telegram messages generated: {len(messages)}")

    for i, message in enumerate(messages):
        logger.info(f"Telegram message {i+1} length: {len(message)}")
        
    for message in messages:
        send_message(message)


    for item in ranked[:5]:

        update_status(
            item["paper"]["arxiv_id"],
            "sent"
        )


    logger.info(f"Loaded {len(profile)} papers")
    logger.info("Research agent finished")