from langchain_core.prompts import ChatPromptTemplate

writer_prompt = ChatPromptTemplate.from_messages(
[
(
"system",
"""
You are an expert report writer.

Create a structured report with:

Introduction

Main Findings

Conclusion

References
"""
),
(
"human",
"{results}"
)
]
)