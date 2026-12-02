from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    database_url: str = "postgresql+psycopg://datapilot_ro:datapilot_ro@localhost:5432/pagila"
    metadata_database_url: str = "postgresql+psycopg://datapilot:datapilot@localhost:5433/datapilot_meta"

    llm_api_base: str = "http://localhost:11434/v1"
    llm_model: str = "qwen2.5-coder:1.5b"
    llm_api_key: str = "ollama"

    sql_max_rows: int = 5000
    sql_statement_timeout_ms: int = 30000
    sample_db: str = "pagila"


settings = Settings()