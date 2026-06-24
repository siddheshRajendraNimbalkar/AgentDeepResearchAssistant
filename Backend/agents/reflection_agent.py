from models.llm import LLMFactory
from prompts.reflection_prompt import reflection_prompt
from schemas.reflection_schema import ReflectionOutput


class ReflectionAgent:

    def __init__(self):

        self.llm = (
            LLMFactory
            .reflector_llm()
            .with_structured_output(
                ReflectionOutput
            )
        )

    def invoke(self, results):

        chain = (
            reflection_prompt
            | self.llm
        )

        return chain.invoke(
            {
                "results": results
            }
        )