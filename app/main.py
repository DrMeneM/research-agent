from app.database import init_database, mark_analyzed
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

    ranked = rank_papers(papers,top_k=10)

    analyses = []

    for item in ranked[:5]:

        paper = item["paper"]

        analysis = analyze_paper(paper)

        mark_analyzed(paper["url"])

        analyses.append(
            {
                "paper": paper,
                "analysis": analysis
            }
        )


    messages = format_report(analyses)

    for message in messages:
        send_message(message)


    logger.info(f"Loaded {len(profile)} papers")
    logger.info("Research agent finished")