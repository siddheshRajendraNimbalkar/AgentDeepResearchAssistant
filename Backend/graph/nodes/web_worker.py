from agents.web_agent import WebAgent
import logging

web_agent = WebAgent()
logger = logging.getLogger(__name__)


def web_worker(state):
    logger.info("web_worker: researching task=%s", state["task"])

    result = web_agent.invoke(
        state["task"]
    )

    logger.info("web_worker: finished task=%s", state["task"])

    return {
        "web_results": [
            {
                "task": state["task"],
                "summary": result.summary,
                "sources": result.sources
            }
        ]
    }