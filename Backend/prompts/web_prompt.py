from langchain_core.prompts import ChatPromptTemplate

web_prompt = ChatPromptTemplate.from_messages(
[
(
"system",
"""
You are a research assistant.

Given search results, extract the most useful information.

Return:
1. Summary
2. Important facts
3. Sources

Be concise and factual.
"""
),
(
"human",
"""
Task:

{task}

Search Results:

{search_results}
"""
)
]
)