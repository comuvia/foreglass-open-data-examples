#!/usr/bin/env python3
"""Load ForeGlass Open Data into pandas (or Polars) with zero API keys."""
import argparse
from pathlib import Path
import duckdb

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://foreglass.ai/open-data/parquet")
    args = ap.parse_args()
    base = args.base.rstrip("/\\")
    src = f"{base}/us-credit-stress-ebp-pit.parquet" if base.startswith("http") else str(Path(base) / "us-credit-stress-ebp-pit.parquet")
    df = duckdb.sql(f"SELECT * FROM read_parquet('{src.replace(chr(39), chr(39)*2)}')").df()
    print(f"Credit Stress EBP rows: {len(df)} | latest date: {df['date'].iloc[-1]} | EBP: {df['excess_bond_premium_pp'].iloc[-1]}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
