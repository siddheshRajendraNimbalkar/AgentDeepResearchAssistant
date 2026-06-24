from agents.writer_agent import WriterAgent
import logging

writer = WriterAgent()
logger = logging.getLogger(__name__)

def writer_node(state):
    logger.info("writer_node: compiling final report from %s web results", len(state["web_results"]))

    report = writer.invoke(
        state["web_results"]
    )

    logger.info("writer_node: final report generated")

    return {
        "final_report": report
    }