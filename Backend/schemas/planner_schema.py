from pydantic import BaseModel, Field

class PlannerBase(BaseModel):
    task: list[str] = Field(
        description="List of research subtasks"
    )