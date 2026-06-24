from typing import TypedDict, Annotated
from operator import add

class ResearchState(TypedDict):

    query: str

    tasks: list[str]

    web_results: Annotated[list, add]

    reflection: str

    final_report: str