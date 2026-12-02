from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from backend.config import settings

_business_engine: Engine | None = None
_metadata_engine: Engine | None = None


def get_business_engine() -> Engine:
    global _business_engine
    if _business_engine is None:
        _business_engine = create_engine(settings.database_url, pool_pre_ping=True)
    return _business_engine


def get_metadata_engine() -> Engine:
    global _metadata_engine
    if _metadata_engine is None:
        _metadata_engine = create_engine(settings.metadata_database_url, pool_pre_ping=True)
    return _metadata_engine


def reset_business_engine(url: str | None = None) -> Engine:
    """Call after changing DATABASE_URL at runtime (e.g. dynamic DB picker in UI)."""
    global _business_engine
    if _business_engine is not None:
        _business_engine.dispose()
        _business_engine = None
    if url:
        from backend.config import settings as s

        object.__setattr__(s, "database_url", url)  # type: ignore[misc]
    return get_business_engine()