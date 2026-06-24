from pydantic import BaseModel


class WebResearchOutput(BaseModel):
    summary: str
    sources: list[str]