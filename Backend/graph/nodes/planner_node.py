from agents.planner_agent import PlannerAgent
import logging

planner_agent = PlannerAgent()
logger = logging.getLogger(__name__)

def planner_node(state):
    logger.info("planner_node: generating tasks for query=%s", state["query"])
    
    task = planner_agent.invoke(
        state["query"]
    )

    logger.info("planner_node: produced %s tasks", len(task.task))

    return {
        "tasks": task.task
    }