from loguru import logger
from pathlib import Path


Path("logs").mkdir(exist_ok=True)


logger.add(
    "logs/research_agent.log",
    rotation="10 MB",
    retention="30 days"
) 
