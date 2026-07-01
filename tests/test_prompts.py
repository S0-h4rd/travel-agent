from app.agent.prompts import UNDERSTAND_PROMPT, ASK_CLARIFICATION_PROMPT, GENERATE_PROMPT


def test_prompts_loaded():
    assert UNDERSTAND_PROMPT is not None
    assert ASK_CLARIFICATION_PROMPT is not None
    assert GENERATE_PROMPT is not None
