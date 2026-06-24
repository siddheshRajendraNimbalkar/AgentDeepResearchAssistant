from agents.reflection_agent import ReflectionAgent
import logging

reflection_agent = ReflectionAgent()
logger = logging.getLogger(__name__)


def reflection_node(state):
    logger.info("reflection_node: reviewing %s research results", len(state["web_results"]))

    result = reflection_agent.invoke(
        state["web_results"]
    )

    logger.info("reflection_node: needs_more_research=%s", result.needs_more_research)

    return {
        "reflection": result.feedback,
        "needs_more_research":
            result.needs_more_research
    }