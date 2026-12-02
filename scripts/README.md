# Sample database setup

## Why download instead of committing SQL?

Pagila is ~3MB of data. We fetch it from GitHub on setup so the repo stays small and you can refresh to the latest upstream dump.

```powershell
python scripts/setup_sample_db.py --sample pagila
docker compose up -d
```

After Postgres starts, verify:

```powershell
docker exec -it datapilot_business psql -U postgres -d pagila -c "\dt"
```

## Switching databases (dynamic connection)

Point `DATABASE_URL` in `.env` at any Postgres instance. The agent uses `tools/schema_tools.py` to introspect `information_schema` and FK metadata — no table list is baked into the app.

Other public options:

- **Pagila** (default) — rental store, rich joins
- **Northwind** — use a Postgres port and set `DATABASE_URL`
- **Your own** — RDS, Neon, local company dump (read-only user)

Re-run schema discovery via `GET /api/v1/schema` after changing the URL.