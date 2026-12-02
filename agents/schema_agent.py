from tools.schema_tools import get_database_schema, get_table_relationships


def run_schema_agent() -> dict:
    return {
        "tables": get_database_schema(),
        "relationships": get_table_relationships(),
    }