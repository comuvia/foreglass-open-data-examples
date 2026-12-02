#!/usr/bin/env python3
"""Build and verify an RFC 8785 evidence bundle for a ForeGlass Open Data Parquet snapshot using `comuvia` SDK (0.1.4+)."""
import argparse
import json
import urllib.request
from pathlib import Path

from comuvia import new_record, snapshot_content, verify_bundle


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--open-data-dir", default="", help="Local open-data directory (offline mode); leave blank for HTTPS")
    ap.add_argument("--dataset-id", default="us-sec-bdc-ai-commitments-pit", help="ForeGlass dataset ID to verify")
    args = ap.parse_args()

    if args.open_data_dir:
        root = Path(args.open_data_dir)
        catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
        ds = next(d for d in catalog["datasets"] if d["dataset_id"] == args.dataset_id)
        pq_bytes = (root / "parquet" / f"{args.dataset_id}.parquet").read_bytes()
    else:
        with urllib.request.urlopen("https://foreglass.ai/open-data/catalog.json", timeout=20) as r:
            catalog = json.loads(r.read().decode("utf-8"))
        ds = next(d for d in catalog["datasets"] if d["dataset_id"] == args.dataset_id)
        with urllib.request.urlopen("https://foreglass.ai" + ds["parquet_url"], timeout=20) as r:
            pq_bytes = r.read()

    # Package the Parquet snapshot bytes into a canonical comuvia 0.1 resource_snapshot record
    pub_date = catalog.get("published_date", "2026-11-30")
    snap = new_record(
        "resource_snapshot",
        id=f"foreglass-{args.dataset_id}",
        data_origin="observed",
        recorded_by="script:foreglass-open-data-examples",
        recorded_at=f"{pub_date}T00:00:00Z",
        resource_type="dataset",
        locator=f"https://foreglass.ai{ds['parquet_url']}",
        language="en",
        source_version=pub_date,
        source_published_at={"date": pub_date, "precision": "day"},
        captured_at=f"{pub_date}T00:00:00Z",
        captured_assets=["parquet"],
        not_captured=[],
        content=snapshot_content(pq_bytes, "application/vnd.apache.parquet"),
    )
    assert snap["content"]["digest"] == ds["parquet_sha256"], "Snapshot digest disagrees with catalog.json"

    # Verify the full bundle offline with retained-byte checks enabled
    key = ("resource_snapshot", snap["id"], snap["revision"])
    report = verify_bundle(
        [snap],
        contents={key: pq_bytes},
        require_retained_content=True,
    )
    assert report.ok, f"comuvia verify_bundle failed: {report.issues}"
    print(
        f"comuvia.verify_bundle PASS: dataset={args.dataset_id} "
        f"records={report.records_checked} contents={report.contents_checked} "
        f"digest={snap['content']['digest'][:24]}..."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
