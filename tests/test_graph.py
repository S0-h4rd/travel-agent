import pytest
from unittest.mock import patch, AsyncMock
from langchain_core.messages import HumanMessage
from app.agent.graph import (
    TravelState,
    check_missing,
    build_understand_node,
    build_search_node,
    build_generate_node,
    build_travel_graph,
    parse_json_from_llm,
)


@pytest.mark.asyncio
async def test_understand_extracts_fields():
    with patch("app.agent.graph.get_llm") as mock_get_llm:
        mock_llm = AsyncMock()
        mock_llm.ainvoke.return_value = type("R", (), {"content": '{"destination": "杭州", "duration_days": 3}'})()
        mock_get_llm.return_value = mock_llm
        node = build_understand_node()
        state = TravelState(messages=[HumanMessage(content="我想去杭州玩3天")])
        result = await node(state)
    assert result["extracted"]["destination"] == "杭州"
    assert result["extracted"]["duration_days"] == 3


def test_check_missing_returns_ask_when_destination_missing():
    state = TravelState(extracted={"destination": None, "duration_days": 3})
    assert check_missing(state) == "ask_clarification"
    assert "destination" in state.missing_fields


def test_check_missing_returns_search_when_complete():
    state = TravelState(extracted={"destination": "杭州", "duration_days": 3})
    assert check_missing(state) == "search"


@pytest.mark.asyncio
async def test_search_node_gathers_results():
    node = build_search_node()
    state = TravelState(extracted={"destination": "杭州", "duration_days": 3})
    with patch("app.agent.graph.get_search_tool") as mock_tool:
        mock_tool.return_value.invoke.return_value = "西湖、灵隐寺"
        result = await node(state)
    assert "西湖" in result["search_results"]


@pytest.mark.asyncio
async def test_generate_node_returns_itinerary():
    node = build_generate_node()
    state = TravelState(
        extracted={"destination": "杭州", "duration_days": 3},
        search_results="西湖",
    )
    with patch("app.agent.graph.get_llm") as mock_get_llm:
        mock_llm = AsyncMock()
        mock_llm.ainvoke.return_value = type("R", (), {"content": '{"title": "杭州3日游", "destination": "杭州", "days": []}'})()
        mock_get_llm.return_value = mock_llm
        result = await node(state)
    assert result["itinerary"]["title"] == "杭州3日游"


@pytest.mark.asyncio
async def test_full_graph_returns_itinerary():
    graph = build_travel_graph()
    state = TravelState(messages=[HumanMessage(content="我想去杭州玩3天")])
    with patch("app.agent.graph.get_llm") as mock_llm, \
         patch("app.agent.graph.get_search_tool") as mock_search:
        llm_instance = AsyncMock()
        llm_instance.ainvoke.side_effect = [
            type("R", (), {"content": '{"destination": "杭州", "duration_days": 3}'})(),
            type("R", (), {"content": '{"title": "杭州3日游", "destination": "杭州", "days": []}'})(),
        ]
        mock_llm.return_value = llm_instance
        mock_search.return_value.invoke.return_value = "西湖攻略"
        result = await graph.ainvoke(state)
    assert result["itinerary"] is not None
    assert result["itinerary"]["destination"] == "杭州"


@pytest.mark.asyncio
async def test_full_graph_returns_clarification():
    graph = build_travel_graph()
    state = TravelState(messages=[HumanMessage(content="我想去旅游")])
    with patch("app.agent.graph.get_llm") as mock_llm:
        llm_instance = AsyncMock()
        llm_instance.ainvoke.return_value = type("R", (), {"content": '{"destination": null, "duration_days": null}'})()
        mock_llm.return_value = llm_instance
        result = await graph.ainvoke(state)
    assert result["clarification"] is not None


def test_parse_json_from_llm_with_markdown_fence():
    text = '```json\n{"destination": "杭州", "duration_days": 3}\n```'
    result = parse_json_from_llm(text)
    assert result["destination"] == "杭州"
    assert result["duration_days"] == 3


def test_parse_json_from_llm_plain_json():
    text = '{"destination": "杭州", "duration_days": 3}'
    result = parse_json_from_llm(text)
    assert result["destination"] == "杭州"
    assert result["duration_days"] == 3


def test_parse_json_from_llm_with_extra_text():
    text = '好的，这是提取结果：\n```json\n{"destination": "杭州"}\n```\n希望对你有帮助！'
    result = parse_json_from_llm(text)
    assert result["destination"] == "杭州"
