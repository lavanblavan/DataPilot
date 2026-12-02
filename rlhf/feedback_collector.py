"""Persist preference pairs to metadata DB — Phase 2."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PreferenceRecord:
    prompt: str
    chosen_sql: str
    rejected_sql: str
    schema_snapshot: str = ""
    reason: str | None = None