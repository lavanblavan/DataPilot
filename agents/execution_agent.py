from tools.sql_tools import execute_sql


def run_execution_agent(sql: str) -> dict:
    return execute_sql(sql)