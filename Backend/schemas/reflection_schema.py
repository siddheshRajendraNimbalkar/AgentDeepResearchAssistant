from pydantic import BaseModel


class ReflectionOutput(BaseModel):

    needs_more_research: bool

    feedback: str