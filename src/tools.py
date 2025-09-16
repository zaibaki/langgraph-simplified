import os
from langchain_tavily import TavilySearch
from langchain_core.tools import tool

from dotenv import load_dotenv
load_dotenv()

@tool
def meaning_of_life() -> str:
    """Returns the meaning of life."""
    return "84"


TAVILY_API_KEY=os.getenv("TAVILY_API_KEY")

tool = TavilySearch(max_results=2)


tools = [tool, meaning_of_life]

# print(tool.invoke("What's a 'node' in LangGraph?"))


