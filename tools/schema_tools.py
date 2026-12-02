"""Runtime PostgreSQL introspection — works with Pagila, Northwind, or any public sample."""

from __future__ import annotations

from sqlalchemy import text

from backend.database.engines import get_business_engine

SCHEMA_SQL = """
SELECT
    c.table_schema,
    c.table_name,
    c.column_name,
    c.data_type,
    c.is_nullable,
    c.character_maximum_length
FROM information_schema.columns c
WHERE c.table_schema NOT IN ('pg_catalog', 'information_schema')
ORDER BY c.table_schema, c.table_name, c.ordinal_position;
"""

FK_SQL = """
SELECT
    tc.table_schema AS source_schema,
    tc.table_name AS source_table,
    kcu.column_name AS source_column,
    ccu.table_schema AS target_schema,
    ccu.table_name AS target_table,
    ccu.column_name AS target_column
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.table_schema = kcu.table_schema
JOIN information_schema.constraint_column_usage ccu
    ON ccu.constraint_name = tc.constraint_name
    AND ccu.table_schema = tc.table_schema
WHERE tc.constraint_type = 'FOREIGN KEY'
ORDER BY tc.table_name, kcu.column_name;
"""


def get_database_schema() -> list[dict]:
    engine = get_business_engine()
    with engine.connect() as conn:
        rows = conn.execute(text(SCHEMA_SQL)).mappings().all()

    by_table: dict[tuple[str, str], dict] = {}
    for row in rows:
        key = (row["table_schema"], row["table_name"])
        if key not in by_table:
            by_table[key] = {
                "schema": row["table_schema"],
                "name": row["table_name"],
                "columns": [],
            }
        by_table[key]["columns"].append(
            {
                "name": row["column_name"],
                "type": row["data_type"],
                "nullable": row["is_nullable"] == "YES",
                "max_length": row["character_maximum_length"],
            }
        )
    return list(by_table.values())


def get_table_relationships() -> list[dict]:
    engine = get_business_engine()
    with engine.connect() as conn:
        rows = conn.execute(text(FK_SQL)).mappings().all()
    return [dict(r) for r in rows]