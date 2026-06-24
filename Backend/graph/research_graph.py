from langgraph.graph import StateGraph, START, END

from state.research_state import ResearchState

from graph.nodes.planner_node import planner_node
from graph.nodes.web_node import web_node
from graph.nodes.web_worker import web_worker
from graph.nodes.writer_node import writer_node
from graph.nodes.reflection_node import reflection_node
from graph.router import route_tasks

builder = StateGraph(ResearchState)

def reflection_router(state):

    if state["needs_more_research"]:
        return "planner"

    return "writer"


builder = StateGraph(
    ResearchState
)

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "web_worker",
    web_worker
)

builder.add_node(
    "reflection",
    reflection_node
)

builder.add_node(
    "writer",
    writer_node
)

builder.add_edge(
    START,
    "planner"
)

builder.add_conditional_edges(
    "planner",
    route_tasks,
    ["web_worker"]
)

builder.add_edge(
    "web_worker",
    "reflection"
)

builder.add_conditional_edges(
    "reflection",
    reflection_router,
    {
        "planner": "planner",
        "writer": "writer"
    }
)

builder.add_edge(
    "writer",
    END
)

graph = builder.compile()