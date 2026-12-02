"""SQL validation and read-only execution stubs (Phase 1)."""

from __future__ import annotations

import re

from sqlalchemy import text

from backend.config import settings
from backend.database.engines import get_business_engine

_FORBIDDEN = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|TRUNCATE|ALTER|CREATE|GRANT|REVOKE|COPY)\b",
    re.IGNORECASE,
)


def validate_sql(sql: str) -> tuple[bool, str | None]:
    stripped = sql.strip().rstrip(";")
    if not stripped:
        return False, "Empty SQL"
    if not re.match(r"(?is)^\s*(WITH\s+.+)?\s*SELECT\b", stripped):
        return False, "Only SELECT (or WITH ... SELECT) statements are allowed"
    if _FORBIDDEN.search(stripped):
        return False, "Disallowed statement keyword detected"
    if ";" in stripped:
        return False, "Multiple statements are not allowed"
    return True, None


def execute_sql(sql: str) -> dict:
    ok, err = validate_sql(sql)
    if not ok:
        return {"ok": False, "error": err, "rows": []}

    engine = get_business_engine()
    timeout = settings.sql_statement_timeout_ms
    limit = settings.sql_max_rows
    wrapped = f"SELECT * FROM ({sql}) AS _dp LIMIT {limit}"

    with engine.connect() as conn:
        conn.execute(text(f"SET statement_timeout = {timeout}"))
        try:
            result = conn.execute(text(wrapped))
            rows = [dict(zip(result.keys(), row, strict=True)) for row in result.fetchall()]
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "error": str(exc), "rows": []}

    return {"ok": True, "error": None, "rows": rows, "row_count": len(rows)}