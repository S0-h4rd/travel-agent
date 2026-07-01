from app.agent.tools import get_llm


def test_get_llm_returns_chatdeepseek():
    llm = get_llm()
    assert llm is not None
    assert llm.model_name == "deepseek-chat"
