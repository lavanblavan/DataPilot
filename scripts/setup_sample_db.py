"""
Download public sample PostgreSQL datasets into scripts/init/<name>/ for Docker init.

Default: Pagila (DVD rental) — https://github.com/devrimgunduz/pagila
"""
from __future__ import annotations

import argparse
import shutil
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INIT_ROOT = ROOT / "scripts" / "init"

PAGILA_BASE = "https://raw.githubusercontent.com/devrimgunduz/pagila/master"
PAGILA_FILES = {
    "pagila-schema.sql": f"{PAGILA_BASE}/pagila-schema.sql",
    # INSERT-based dump — reliable for Docker init (no COPY file paths)
    "pagila-insert-data.sql": f"{PAGILA_BASE}/pagila-insert-data.sql",
}


def download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"  GET {url}")
    with urllib.request.urlopen(url, timeout=120) as resp:
        dest.write_bytes(resp.read())


def setup_pagila() -> None:
    out = INIT_ROOT / "pagila"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # Docker runs *.sql in lexical order — prefix numbers for load order
    order = [
        ("01-schema.sql", PAGILA_FILES["pagila-schema.sql"]),
        ("02-insert-data.sql", PAGILA_FILES["pagila-insert-data.sql"]),
    ]
    for name, url in order:
        download(url, out / name)
    ro_user = out / "03-readonly-role.sql"
    ro_user.write_text(
        """
CREATE ROLE datapilot_ro WITH LOGIN PASSWORD 'datapilot_ro';
GRANT CONNECT ON DATABASE pagila TO datapilot_ro;
GRANT USAGE ON SCHEMA public TO datapilot_ro;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO datapilot_ro;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO datapilot_ro;
""".strip()
        + "\n",
        encoding="utf-8",
    )
    print(f"Pagila init SQL ready in {out}")


SAMPLES = {"pagila": setup_pagila}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", default="pagila", choices=SAMPLES.keys())
    args = parser.parse_args()
    print(f"Setting up sample database: {args.sample}")
    SAMPLES[args.sample]()
    return 0


if __name__ == "__main__":
    sys.exit(main())