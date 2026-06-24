from models.llm import LLMFactory
from prompts.web_prompt import web_prompt
from schemas.web_schema import WebResearchOutput
from tools.tavily_tool import search_tool


class WebAgent:

    def __init__(self):

        self.llm = (
            LLMFactory
            .get_llm()
            .with_structured_output(WebResearchOutput)
        )

    def invoke(self, task: str):

        search_results = search_tool.invoke({"query": task})

        chain = web_prompt | self.llm

        response = chain.invoke(
            {
                "task": task,
                "search_results": search_results
            }
        )

        return response