import { useCallback, useEffect, useState } from "react";
import "./App.css";

type Health = {
  status: string;
  business_database: { ok: boolean; sample: string; error: string | null };
};

type SchemaResponse = {
  table_count: number;
  tables: { schema: string; name: string; columns: { name: string; type: string }[] }[];
};

const sections = ["Chat", "Results", "Analytics", "Feedback & DPO"] as const;

export default function App() {
  const [section, setSection] = useState<(typeof sections)[number]>("Chat");
  const [health, setHealth] = useState<Health | null>(null);
  const [schema, setSchema] = useState<SchemaResponse | null>(null);
  const [loadingSchema, setLoadingSchema] = useState(false);

  useEffect(() => {
    fetch("/api/v1/health")
      .then((r) => r.json())
      .then(setHealth)
      .catch(() => setHealth(null));
  }, []);

  const loadSchema = useCallback(async () => {
    setLoadingSchema(true);
    try {
      const r = await fetch("/api/v1/schema");
      setSchema(await r.json());
    } finally {
      setLoadingSchema(false);
    }
  }, []);

  return (
    <div className="layout">
      <aside className="sidebar">
        <h1>DataPilot</h1>
        <p className="tagline">Dynamic PostgreSQL · Pagila by default</p>
        <nav>
          {sections.map((s) => (
            <button
              key={s}
              type="button"
              className={section === s ? "nav active" : "nav"}
              onClick={() => setSection(s)}
            >
              {s}
            </button>
          ))}
        </nav>
        <div className="health">
          <strong>API</strong>
          <span>{health?.status ?? "…"}</span>
          {health && (
            <small>
              Business DB: {health.business_database.ok ? "connected" : "down"} (
              {health.business_database.sample})
            </small>
          )}
        </div>
      </aside>
      <main>
        {section === "Chat" && (
          <section>
            <h2>Chat</h2>
            <p>LangGraph agent wiring comes in Phase 1. Schema is already dynamic.</p>
            <button type="button" onClick={loadSchema} disabled={loadingSchema}>
              {loadingSchema ? "Loading…" : "Introspect live schema"}
            </button>
            {schema && (
              <p>
                Discovered <strong>{schema.table_count}</strong> tables (e.g.{" "}
                {schema.tables.slice(0, 4).map((t) => t.name).join(", ")}…)
              </p>
            )}
          </section>
        )}
        {section === "Results" && <p>Query results table — Phase 1</p>}
        {section === "Analytics" && <p>Charts & insights — Phase 2</p>}
        {section === "Feedback & DPO" && <p>Preference pairs & training stats — Phase 2–3</p>}
      </main>
    </div>
  );
}