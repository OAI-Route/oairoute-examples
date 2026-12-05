"""LangChain's ChatOpenAI pointed at OAIRoute.

Install:
    pip install langchain-openai
"""

import os

from langchain_openai import ChatOpenAI

api_key = os.environ.get("OAIROUTE_API_KEY")
if not api_key:
    raise SystemExit("Set OAIROUTE_API_KEY first")

llm = ChatOpenAI(
    model=os.environ.get("OAIROUTE_MODEL", "claude-opus-5"),
    base_url=os.environ.get("OAIROUTE_BASE_URL", "https://api.oairoute.com/v1"),
    api_key=api_key,
)

answer = llm.invoke("Explain what an API gateway does in two sentences.")
print(answer.content)
