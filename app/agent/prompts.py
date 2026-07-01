from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

UNDERSTAND_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """你是一位专业的旅行规划助手。请从用户输入中提取以下字段，并以 JSON 格式返回：
{{
  "destination": "目的地（城市/国家）",
  "duration_days": "行程天数，数字",
  "start_date": "开始日期，用户没提则 null",
  "end_date": "结束日期，用户没提则 null",
  "budget": "预算描述，用户没提则 null",
  "travelers": "出行人数，数字，用户没提则 null",
  "interests": ["兴趣标签数组，如 '人文', '美食', '自然'"],
  "notes": "其他补充信息"
}}
只返回 JSON，不要解释。"""),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}"),
])

ASK_CLARIFICATION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """你正在帮用户规划旅行。以下关键信息缺失，请用友好的中文提出一个简洁的追问，每次只问最重要的一点：
缺失字段：{missing_fields}
已知信息：{known_info}
只返回要问的问题文本，不要多余内容。"""),
])

GENERATE_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """你是一位专业的旅行规划师。请根据以下信息生成一份详细的中文行程规划，并以严格的 JSON 格式返回：
{{
  "title": "行程标题",
  "destination": "目的地",
  "duration_days": 3,
  "start_date": "开始日期或 null",
  "end_date": "结束日期或 null",
  "budget": "预算描述",
  "travelers": 2,
  "interests": ["人文", "美食"],
  "days": [
    {{
      "day": 1,
      "theme": "当日主题",
      "activities": [
        {{"time": "09:00", "name": "景点名", "type": "sight|food|transport|accommodation", "description": "简介", "cost": 0}}
      ],
      "meals": [
        {{"type": "breakfast|lunch|dinner", "recommendation": "餐厅名", "cuisine": "菜系", "cost": 100}}
      ],
      "transport": "当日交通建议",
      "accommodation": "住宿建议"
    }}
  ],
  "total_budget": 2800,
  "tips": "旅行小贴士"
}}
请确保 JSON 格式正确，可以被 Python json.loads 解析。"""),
    MessagesPlaceholder(variable_name="history"),
    ("human", "目的地：{destination}，天数：{duration_days}，预算：{budget}，人数：{travelers}，兴趣：{interests}。搜索信息：{search_results}"),
])
