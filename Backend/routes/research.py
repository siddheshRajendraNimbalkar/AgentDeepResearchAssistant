from fastapi import APIRouter
from schemas.request import ResearchRequest
from graph.research_graph import graph
router = APIRouter()

@router.post("/research")
async def research(
    request: ResearchRequest
):
    result = graph.invoke(
        {
            "query": request.query
        }
    )

    return {
        "report":
            result["final_report"]
    }
