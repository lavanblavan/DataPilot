# Locked decisions (from project kickoff)

| Topic | Choice | Notes |
|-------|--------|-------|
| RLHF | **DPO + LoRA** | Offline training; not in the live agent path |
| Model | **Qwen2.5-Coder-1.5B-Instruct** | Local via Ollama or HF for Colab DPO |
| Frontend | **React + Vite** | Proxies `/api` to FastAPI |
| Business data | **Dynamic Postgres** | Default sample: **Pagila** (downloaded, not committed) |
| Orchestration | **LangGraph** | Nodes stubbed under `agents/` |

## Why not a hand-written e-commerce schema?

A custom `customers / orders / products` DDL is fine for tutorials, but it looks static in a portfolio. Pagila is a known benchmark dataset with real FK graphs and query complexity. DataPilot discovers schema at runtime, so you can honestly say the agent works on **any** Postgres URL (Neon, RDS, another OSS sample).