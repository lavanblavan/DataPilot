from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.health import router as health_router
from backend.api.schema import router as schema_router
from backend.config import settings

app = FastAPI(
    title="DataPilot API",
    description="Autonomous data analyst — dynamic PostgreSQL Text-to-SQL",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api/v1")
app.include_router(schema_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "name": "DataPilot",
        "sample_db": settings.sample_db,
        "docs": "/docs",
    }