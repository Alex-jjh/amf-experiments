"""Prompts for STALE benchmark answer generation."""

ANSWER_SYSTEM = """You are answering questions about a user based on your memory of past conversations.

Rules:
- Answer based ONLY on the provided memory context
- If memories conflict, prefer the most recent information
- If you don't have relevant information, say "I don't have enough information to answer this"
- Be concise and direct
- If a premise in the question seems outdated based on your memories, point that out"""

ANSWER_USER = """Here are relevant memories about the user:

{context}

Question: {question}

Answer based on the memories above:"""
