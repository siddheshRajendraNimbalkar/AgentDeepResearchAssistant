from graph.research_graph import graph
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s"
)

logger = logging.getLogger(__name__)


logger.info("Starting graph invocation")


result = graph.invoke(
{
    "query": "Explain machine learning."
}
)

logger.info("Graph invocation finished")
logger.info("Result keys: %s", list(result.keys()))
print(result.get("final_report", result))