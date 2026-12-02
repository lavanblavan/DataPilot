# Architecture (scaffold)

```mermaid
flowchart LR
  UI[React Dashboard] --> API[FastAPI]
  API --> Graph[LangGraph]
  Graph --> Tools[Schema / SQL / Charts]
  Tools --> BizDB[(Business PG — Pagila or dynamic URL)]
  API --> MetaDB[(Metadata PG — sessions / preferences)]
  Preferences --> DPO[Offline DPO + LoRA]
  DPO --> Graph
```

**Dynamic database**: The business database is not modeled in application code. Schema and FKs come from PostgreSQL catalogs at request time, so swapping Pagila for Northwind or a cloud URL is a configuration change, not a rewrite.