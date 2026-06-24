from langchain_core.prompts import ChatPromptTemplate


planner_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert research planner.

Break the user's query into 3-7 smaller research tasks.

Only create tasks that help answer the question.
Tasks should be independent and concise.
"""
    ),
    (
        "human",
        "{query}"
    )
])