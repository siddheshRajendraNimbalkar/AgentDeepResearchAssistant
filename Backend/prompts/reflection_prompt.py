from langchain_core.prompts import ChatPromptTemplate


reflection_prompt = ChatPromptTemplate.from_messages(
[
(
"system",
"""
Review research findings.

Determine:

1. Is information sufficient?
2. Are important topics missing?
3. Is additional research needed?

Respond honestly.
"""
),
(
"human",
"{results}"
)
]
)