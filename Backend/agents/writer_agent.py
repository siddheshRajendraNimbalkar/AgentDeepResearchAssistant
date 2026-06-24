from models.llm import LLMFactory
from prompts.writer_prompt import writer_prompt
from schemas.writer_schema import WriterOutput


class WriterAgent:

    def __init__(self):

        self.llm = (
            LLMFactory
            .get_llm()
            .with_structured_output(WriterOutput)
        )

    def invoke(self, results):

        chain = writer_prompt | self.llm

        response = chain.invoke(
            {
                "results": results
            }
        )

        return response.report