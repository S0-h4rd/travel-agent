# Travel Agent

AI travel itinerary planner powered by LangGraph and DeepSeek.

## Tech Stack

- **Framework**: FastAPI + Uvicorn
- **Validation**: Pydantic v2 + pydantic-settings
- **Database**: SQLAlchemy 2.0 (async) + asyncpg + Alembic
- **AI**: LangGraph + LangChain + DeepSeek
- **Search**: DuckDuckGo Search

## Getting Started

1. Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

2. Install dependencies:
   ```bash
   python -m pip install -e ".[dev]"
   ```

3. Start the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Development

- Run tests: `pytest`
- Lint: `ruff check .`
