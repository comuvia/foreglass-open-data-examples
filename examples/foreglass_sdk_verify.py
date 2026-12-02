#!/usr/bin/env python3
"""Verify SHA-256 digests of ForeGlass Open Data Parquet files against catalog.json."""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

def sha256_bytes(b: bytes) -> str:
    return "sha256:" + hashlib.sha256(b).hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--open-data-dir", default="", help="Local open-data directory (offline mode); leave blank for HTTPS")
    args = ap.parse_args()

    if args.open_data_dir:
        root = Path(args.open_data_dir)
        catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
        for ds in catalog["datasets"]:
            pq = root / "parquet" / f"{ds['dataset_id']}.parquet"
            got = sha256_bytes(pq.read_bytes())
            assert got == ds["parquet_sha256"], f"Digest mismatch on {ds['dataset_id']}"
        print(f"Verified SHA-256 digests for all {len(catalog['datasets'])} local Parquet datasets.")
    else:
        with urllib.request.urlopen("https://foreglass.ai/open-data/catalog.json", timeout=20) as r:
            catalog = json.loads(r.read().decode("utf-8"))
        ds = catalog["datasets"][0]
        with urllib.request.urlopen("https://foreglass.ai" + ds["parquet_url"], timeout=20) as r:
            got = sha256_bytes(r.read())
        assert got == ds["parquet_sha256"]
        print(f"Verified live SHA-256 for {ds['dataset_id']}: {got[:24]}...")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
