from fastapi import APIRouter, Query

from backend.database.engines import reset_business_engine
from tools.schema_tools import get_database_schema, get_table_relationships

router = APIRouter(tags=["schema"])


@router.get("/schema")
def schema(database_url: str | None = Query(None, description="Optional override for dynamic DB")):
    if database_url:
        reset_business_engine(database_url)
    tables = get_database_schema()
    relationships = get_table_relationships()
    return {
        "table_count": len(tables),
        "tables": tables,
        "relationships": relationships,
    }