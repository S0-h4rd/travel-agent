import asyncio
import json
from typing import Annotated, Any
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field
from app.agent.tools import get_llm, get_search_tool


class TravelState(BaseModel):
    messages: Annotated[list[BaseMessage], add_messages] = Field(default_factory=list)
    extracted: dict[str, Any] = Field(default_factory=dict)
    missing_fields: list[str] = Field(default_factory=list)
    search_results: str = ""
    itinerary: dict[str, Any] | None = None
    clarification: str | None = None
    conversation_id: str | None = None


def parse_json_from_llm(text: str) -> dict[str, Any]:
    text = text.strip()
    # 移除 markdown 代码围栏
    if text.startswith("```json"):
        text = text[len("```json"):]
    elif text.startswith("```"):
        text = text[len("```"):]
    if text.endswith("```"):
        text = text[:-3]
    text = text.strip()

    # 尝试提取第一个 { 到最后一个 } 之间的内容
    try:
        start = text.index("{")
        end = text.rindex("}") + 1
        return json.loads(text[start:end])
    except ValueError:
        pass

    # 尝试提取第一个 [ 到最后一个 ] 之间的内容
    try:
        start = text.index("[")
        end = text.rindex("]") + 1
        return json.loads(text[start:end])
    except ValueError:
        pass

    raise json.JSONDecodeError("No JSON object found in LLM response", text, 0)


REQUIRED_FIELDS = ["destination", "duration_days"]


def build_understand_node():
    from app.agent.prompts import UNDERSTAND_PROMPT

    async def understand(state: TravelState) -> dict:
        llm = get_llm(temperature=0.2)
        last_user_message = ""
        for msg in reversed(state.messages):
            if isinstance(msg, HumanMessage):
                last_user_message = msg.content
                break
        messages = UNDERSTAND_PROMPT.format_messages(history=state.messages, input=last_user_message)
        response = await llm.ainvoke(messages)
        try:
            extracted = parse_json_from_llm(response.content)
        except json.JSONDecodeError:
            extracted = {"destination": None, "duration_days": None}
        return {"extracted": extracted}

    return understand


def check_missing(state: TravelState) -> str:
    missing = []
    for field in REQUIRED_FIELDS:
        if state.extracted.get(field) in (None, "", [], {}):
            missing.append(field)
    state.missing_fields = missing
    if missing:
        return "ask_clarification"
    return "search"


def build_ask_clarification_node():
    from app.agent.prompts import ASK_CLARIFICATION_PROMPT

    async def ask_clarification(state: TravelState) -> dict:
        llm = get_llm(temperature=0.3)
        messages = ASK_CLARIFICATION_PROMPT.format_messages(
            missing_fields=", ".join(state.missing_fields),
            known_info=json.dumps(state.extracted, ensure_ascii=False),
        )
        response = await llm.ainvoke(messages)
        return {
            "clarification": response.content.strip(),
            "messages": [AIMessage(content=response.content.strip())],
        }

    return ask_clarification


def build_search_node():

    async def search(state: TravelState) -> dict:
        search_tool = get_search_tool()
        destination = state.extracted.get("destination", "")
        duration = state.extracted.get("duration_days", "")
        queries = [
            f"{destination} {duration}日游攻略 必去景点",
            f"{destination} 美食推荐",
            f"{destination} 住宿推荐",
        ]
        results = []
        for q in queries:
            try:
                results.append(str(await asyncio.to_thread(search_tool.invoke, q)))
            except Exception as e:
                results.append(f"搜索失败: {e}")
        return {"search_results": "\n---\n".join(results)}

    return search


def build_generate_node():
    from app.agent.prompts import GENERATE_PROMPT

    async def generate(state: TravelState) -> dict:
        llm = get_llm(temperature=0.7)
        extracted = state.extracted
        messages = GENERATE_PROMPT.format_messages(
            history=state.messages,
            destination=extracted.get("destination", ""),
            duration_days=extracted.get("duration_days", ""),
            budget=extracted.get("budget", "中等"),
            travelers=extracted.get("travelers", 2),
            interests=", ".join(extracted.get("interests", ["综合"])),
            search_results=state.search_results,
        )
        response = await llm.ainvoke(messages)
        try:
            itinerary = parse_json_from_llm(response.content)
        except json.JSONDecodeError:
            itinerary = {
                "title": "行程生成失败",
                "destination": extracted.get("destination", ""),
                "days": [],
                "total_budget": 0,
                "tips": "请重试",
            }
        return {
            "itinerary": itinerary,
            "messages": [AIMessage(content=json.dumps(itinerary, ensure_ascii=False))],
        }

    return generate


def build_travel_graph() -> StateGraph:
    builder = StateGraph(TravelState)
    builder.add_node("understand", build_understand_node())
    builder.add_node("ask_clarification", build_ask_clarification_node())
    builder.add_node("search", build_search_node())
    builder.add_node("generate", build_generate_node())

    builder.set_entry_point("understand")
    builder.add_conditional_edges("understand", check_missing)
    builder.add_edge("ask_clarification", END)
    builder.add_edge("search", "generate")
    builder.add_edge("generate", END)

    return builder.compile()
