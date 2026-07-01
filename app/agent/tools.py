from langchain_deepseek import ChatDeepSeek
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools.tavily_search import TavilySearchResults
from app.config import settings


def get_llm(model: str = "deepseek-chat", temperature: float = 0.7) -> ChatDeepSeek:
    return ChatDeepSeek(
        model=model,
        api_key=settings.deepseek_api_key,
        temperature=temperature,
    )


def get_search_tool():
    if settings.tavily_api_key:
        return TavilySearchResults(max_results=5, tavily_api_key=settings.tavily_api_key)
    return DuckDuckGoSearchRun()
