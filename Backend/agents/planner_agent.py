from models.llm import LLMFactory
from prompts.planner_prompt import planner_prompt
from schemas.planner_schema import PlannerBase

class PlannerAgent:

    def __init__(self):
        """
        Initializes the PlannerAgent with a language model and a prompt for planning tasks.
        """
        
        self.llm = (
            LLMFactory.planner_llm()
            .with_structured_output(PlannerBase)
        )
        self.prompt = planner_prompt

    def invoke(self, query: str):
        """
        Invokes the planner agent to generate a plan based on the provided task.

        Args:
            task (PlannerBase): The task for which to generate a plan.

        Returns:
            str: The generated plan as a string.
        """
        
        chain = self.prompt | self.llm
        plan = chain.invoke({
            "query": query
        })

        return plan