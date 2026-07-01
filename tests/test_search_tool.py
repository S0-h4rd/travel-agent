from unittest.mock import patch
from app.agent.tools import get_search_tool


def test_search_tool_defaults_to_duckduckgo(monkeypatch):
    monkeypatch.setattr("app.agent.tools.settings.tavily_api_key", "")
    with patch("app.agent.tools.DuckDuckGoSearchRun") as mock_ddg:
        mock_ddg.return_value.name = "duckduckgo_search"
        tool = get_search_tool()
        assert tool.name == "duckduckgo_search"
        mock_ddg.assert_called_once()


def test_search_tool_uses_tavily_when_key_set(monkeypatch):
    monkeypatch.setattr("app.agent.tools.settings.tavily_api_key", "test-tavily-key")
    with patch("app.agent.tools.TavilySearchResults") as mock_tavily:
        mock_tavily.return_value.name = "tavily_search_results_json"
        tool = get_search_tool()
        assert tool.name == "tavily_search_results_json"
        mock_tavily.assert_called_once()
