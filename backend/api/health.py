from fastapi import APIRouter
from sqlalchemy import text

from backend.config import settings
from backend.database.engines import get_business_engine, get_metadata_engine

router = APIRouter(tags=["health"])


@router.get("/health")
def health():
    business_ok = False
    metadata_ok = False
    business_detail = ""
    metadata_detail = ""

    try:
        with get_business_engine().connect() as conn:
            conn.execute(text("SELECT 1"))
            business_ok = True
    except Exception as exc:  # noqa: BLE001
        business_detail = str(exc)

    try:
        with get_metadata_engine().connect() as conn:
            conn.execute(text("SELECT 1"))
            metadata_ok = True
    except Exception as exc:  # noqa: BLE001
        metadata_detail = str(exc)

    return {
        "status": "ok" if business_ok and metadata_ok else "degraded",
        "business_database": {"ok": business_ok, "sample": settings.sample_db, "error": business_detail or None},
        "metadata_database": {"ok": metadata_ok, "error": metadata_detail or None},
    }