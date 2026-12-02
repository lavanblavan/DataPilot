-- DataPilot operational / RLHF metadata (separate from business Pagila DB)

CREATE TABLE IF NOT EXISTS agent_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    title TEXT,
    database_url_hint TEXT,
    sample_db_name TEXT DEFAULT 'pagila'
);

CREATE TABLE IF NOT EXISTS query_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID REFERENCES agent_sessions(id) ON DELETE CASCADE,
    user_question TEXT NOT NULL,
    generated_sql TEXT,
    execution_status TEXT,
    execution_error TEXT,
    row_count INTEGER,
    duration_ms INTEGER,
    reasoning_summary TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS feedback (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    query_history_id UUID REFERENCES query_history(id) ON DELETE SET NULL,
    rating INTEGER CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS preferences (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    prompt TEXT NOT NULL,
    schema_snapshot TEXT,
    chosen_sql TEXT NOT NULL,
    rejected_sql TEXT NOT NULL,
    reason TEXT,
    source TEXT DEFAULT 'human',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS training_runs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    model_base TEXT NOT NULL,
    method TEXT NOT NULL DEFAULT 'dpo',
    config JSONB,
    metrics JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_query_history_session ON query_history(session_id);
CREATE INDEX IF NOT EXISTS idx_preferences_created ON preferences(created_at DESC);