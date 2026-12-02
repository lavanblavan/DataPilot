# DataPilot

Autonomous data analyst agent: natural language → SQL → execution → insights, with human preference collection and offline DPO training.

## Dynamic sample database (not a custom static schema)

DataPilot is designed to work against **any PostgreSQL database** the agent can connect to. For development and demos we use **[Pagila](https://github.com/devrimgunduz/pagila)** — the standard PostgreSQL port of MySQL’s Sakila DVD rental dataset. It is widely used for SQL learning and benchmarking, loads with real relationships and data volume, and makes “schema-aware” behavior credible: tables and FKs are discovered at runtime, not hardcoded.

Alternatives you can swap in via `SAMPLE_DB` in `.env` (see `scripts/`):

| Dataset    | Use case              | Source                          |
|-----------|------------------------|---------------------------------|
| `pagila`  | Retail/rental analytics (default) | [devrimgunduz/pagila](https://github.com/devrimgunduz/pagila) |
| `northwind` | Classic sales/orders | Community Postgres ports        |
| `your_url` | Company / cloud DB   | Set `DATABASE_URL` only         |

## Quick start

```bash
# 1. Business DB (Pagila) + app metadata DB
docker compose up -d

# 2. Python backend
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env
uvicorn backend.main:app --reload

# 3. React frontend
cd frontend && npm install && npm run dev
```

- API: http://localhost:8000/docs  
- UI: http://localhost:5173  

## Repository layout

```
backend/     FastAPI, metadata DB, session APIs
agents/      LangGraph workflow (nodes TBD)
tools/       Schema, SQL, chart tools
rlhf/        Preference collection & dataset builders
training/    DPO / evaluation (Colab-friendly)
frontend/    React + Vite dashboard
scripts/     Download & init sample databases
```

## Roadmap

See project plan: Phase 1 agent → Phase 2 feedback UI → Phase 3 DPO → Phase 4 integration.

## Security

Read-only DB role for agent execution, `SELECT`-only validation, timeouts and row limits — implement before production use.