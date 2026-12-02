from tools.chart_tools import create_chart


def run_visualization_agent(rows: list[dict], chart_type: str = "bar") -> dict:
    if not rows:
        return {"status": "no_data"}
    keys = list(rows[0].keys())
    x, y = keys[0], keys[-1] if len(keys) > 1 else keys[0]
    return create_chart(chart_type, rows, x, y)