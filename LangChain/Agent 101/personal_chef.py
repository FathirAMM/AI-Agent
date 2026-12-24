"""Personal Chef agent: give it your leftover ingredients, it searches the web for recipes.

Used by LangGraph Studio (see langgraph.json) and by `python main.py`.
"""

import os
from typing import Any, Dict

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool

load_dotenv()

MODEL = os.getenv("CHEF_MODEL", "gpt-5-nano")

SYSTEM_PROMPT = """
You are a personal chef. The user will give you a list of ingredients they have left over in their house.

Using the web search tool, search the web for recipes that can be made with the ingredients they have.

Return recipe suggestions and eventually the recipe instructions to the user, if requested.
"""


@tool
def web_search(query: str) -> Dict[str, Any]:
    """Search the web for information"""
    if not os.getenv("TAVILY_API_KEY"):
        return {"error": "TAVILY_API_KEY is not set, so web search is unavailable."}
    from tavily import TavilyClient  # created here so importing this file never needs the key

    return TavilyClient().search(query)


agent = create_agent(model=MODEL, tools=[web_search], system_prompt=SYSTEM_PROMPT)
