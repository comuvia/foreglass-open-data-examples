#!/usr/bin/env python3
"""Query ForeGlass Open Data Parquet files with DuckDB (supports local directory or live HTTPS)."""
import argparse
from pathlib import Path
import duckdb

DEFAULT_BASE = "https://foreglass.ai/open-data/parquet"

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=DEFAULT_BASE, help="Base URL or local directory containing *.parquet")
    args = ap.parse_args()
    base = args.base.rstrip("/\\")

    def loc(name: str) -> str:
        if base.startswith("http"):
            return f"{base}/{name}.parquet"
        return str(Path(base) / f"{name}.parquet")

    con = duckdb.connect(":memory:")
    for ds in ["us-minsky-keen-macro-dynamics-cube", "us-sec-bdc-ai-commitments-pit", "us-banking-tail-risk-pit"]:
        path = loc(ds).replace("'", "''")
        cnt = con.execute(f"SELECT COUNT(*) FROM read_parquet('{path}')").fetchone()[0]
        print(f"{ds}: {cnt} rows")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
