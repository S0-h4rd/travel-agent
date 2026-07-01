# Travel Agent - AI 旅游规划师

基于 LangGraph + DeepSeek 的旅游建议智能体，提供自然语言行程规划服务。

## 技术栈

- 后端：FastAPI + SQLAlchemy + Alembic + LangGraph + DeepSeek
- 数据库：本地开发使用 SQLite，生产环境可切换至 PostgreSQL
- 前端：Vue 3 + Vite + TypeScript + Element Plus + Pinia

## 环境准备

- Python 3.11+
- Node.js 18+
- DeepSeek API Key

## 后端启动（本地 SQLite 开发）

```bash
# 1. 进入项目目录
cd travel-agent

# 2. 创建虚拟环境并安装依赖
python -m pip install -e ".[dev]"

# 3. 配置环境变量
cp .env.example .env
# 编辑 .env，填入 DEEPSEEK_API_KEY

# 4. 运行数据库迁移
alembic upgrade head

# 5. 启动服务
uvicorn app.main:app --reload
```

后端默认运行在 http://localhost:8000

## 前端启动

```bash
cd web
npm install
npm run dev
```

前端默认运行在 http://localhost:5173

## 运行测试

```bash
pytest tests/ -v
```

## 生产部署（Docker + PostgreSQL）

```bash
# 设置环境变量
export DEEPSEEK_API_KEY=your_key

# 启动服务
docker-compose up -d
```

## 环境变量说明

| 变量 | 说明 | 必填 |
|---|---|---|
| DEEPSEEK_API_KEY | DeepSeek API Key | 是 |
| DATABASE_URL | 数据库连接字符串 | 否，默认 SQLite |
| TAVILY_API_KEY | Tavily API Key（可选，替代 DuckDuckGo） | 否 |
| CORS_ORIGINS | 前端地址 | 否，默认 http://localhost:5173 |
