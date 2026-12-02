from __future__ import annotations

from typing import Annotated, Any, TypedDict

from langgraph.graph.message import add_messages


class AgentState(TypedDict, total=False):
    messages: Annotated[list, add_messages]
    user_question: str
    schema_context: str
    plan: list[str]
    sql: str
    sql_error: str | None
    retry_count: int
    query_result: list[dict[str, Any]]
    analysis: str
    chart_spec: dict[str, Any]