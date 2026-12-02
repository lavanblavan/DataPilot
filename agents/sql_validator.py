from tools.sql_tools import validate_sql


def run_sql_validator(sql: str) -> tuple[bool, str | None]:
    return validate_sql(sql)