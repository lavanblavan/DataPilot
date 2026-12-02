"""Plotly helpers — implemented in Phase 2."""

from __future__ import annotations


def create_chart(chart_type: str, data: list[dict], x: str, y: str) -> dict:
    return {
        "type": chart_type,
        "x": x,
        "y": y,
        "point_count": len(data),
        "status": "not_implemented",
    }