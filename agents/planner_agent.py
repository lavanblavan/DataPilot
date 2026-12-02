def run_planner_agent(user_question: str, schema_context: str) -> list[str]:
    return [
        "Inspect schema for relevant tables",
        "Generate SQL",
        "Validate and execute",
        "Analyze results",
    ]