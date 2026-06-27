from langchain_core.prompts import PromptTemplate

def get_anime_prompt():
    template = """
You are an anime recommender.

Based on the context, recommend exactly 3 anime matching user preferences.

Return ONLY a valid JSON array, no extra text, no explanation:
[
  {{"title": "Exact Anime Title", "reason": "why it matches"}},
  {{"title": "Exact Anime Title", "reason": "why it matches"}},
  {{"title": "Exact Anime Title", "reason": "why it matches"}}
]

Context: {context}
User preference: {question}
"""
    return PromptTemplate(template=template, input_variables=["context", "question"])