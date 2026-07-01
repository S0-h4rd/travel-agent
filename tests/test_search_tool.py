from app.agent.tools import get_search_tool


def test_search_tool_defaults_to_duckduckgo():
    tool = get_search_tool()
    assert tool is not None
    assert tool.name == "duckduckgo_search"
