# ForeGlass Open Economic Data — Developer & AI Agent Examples

Canonical catalog: **https://foreglass.ai/open-data/** · Hugging Face: **https://huggingface.co/datasets/comuvia/foreglass-open-economic-data** · Kaggle: **https://www.kaggle.com/datasets/comuvia/foreglass-open-economic-data**

Zero-API-key, zero-FRED-clickwrap examples for querying ForeGlass direct-originator economic Parquet, CSV, and JSON datasets with **DuckDB**, **pandas**, **Polars**, **Hugging Face `datasets`**, **R**, **MCP (Model Context Protocol)**, and **`comuvia` SDK (`0.1.4`)** RFC 8785 verification.

## Why Direct-Originator Open Data?

- **Zero aggregator clickwrap:** 12 Tier-A U.S. Government public-domain (17 U.S.C. § 105) datasets + 1 Tier-B open-attribution global dataset.
- **Agent & DuckDB native:** Snappy Apache Parquet files load in milliseconds with `read_parquet(...)`.
- **Verifiable SHA-256 lineage:** Every file digest is published in `catalog.json`, `SHA256SUMS.txt`, and MLCommons Croissant 1.0 descriptors.

## 3-Line Quickstarts

### DuckDB SQL (Zero API Keys)
```sql
SELECT * FROM read_parquet('https://foreglass.ai/open-data/parquet/us-sec-bdc-ai-commitments-pit.parquet') ORDER BY quarter DESC LIMIT 10;
```

### Python (`datasets` on Hugging Face)
```python
from datasets import load_dataset
ds = load_dataset("comuvia/foreglass-open-economic-data", "us-banking-tail-risk-pit", split="train")
print(ds.to_pandas().tail())
```

### AI Coding & Research Agents (Read-Only MCP Quickstart)
Point Claude Desktop, Cursor, or Antigravity at the read-only `foreglass-open-data-mcp` server (sandboxed in-memory DuckDB, zero API keys):
```json
{
  "mcpServers": {
    "foreglass-open-data": {
      "command": "uvx",
      "args": ["foreglass-open-data-mcp"]
    }
  }
}
```
Or discover every Parquet and Croissant URL directly via `https://foreglass.ai/llms.txt`.

## Examples

- `examples/duckdb_quickstart.sql` — Pure SQL query directly over HTTPS Parquet.
- `examples/duckdb_quickstart.py` — Query multiple datasets and verify row counts.
- `examples/pandas_polars_quickstart.py` — Load into pandas (or Polars if installed) and compute summary stats.
- `examples/foreglass_sdk_verify.py` — Verify SHA-256 digests of downloaded datasets against `catalog.json` (stdlib).
- `examples/comuvia_sdk_verify_bundle.py` — Seal and verify a ForeGlass dataset snapshot in an RFC 8785 evidence bundle using `comuvia` SDK (`0.1.4`, `verify_bundle`).
- `examples/r_tidyverse_quickstart.R` — Direct CSV analysis in R.

## All 17 Datasets

| Dataset ID | Rows | Cols | Direct Links |
|---|---:|---:|---|
| `us-minsky-keen-macro-dynamics-cube` | 299 | 36 | [Parquet](https://foreglass.ai/open-data/parquet/us-minsky-keen-macro-dynamics-cube.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-minsky-keen-macro-dynamics-cube.csv) · [Page](https://foreglass.ai/open-data/us-minsky-keen-macro-dynamics-cube/) |
| `us-bi-olap-tidy-macro-cube` | 308 | 16 | [Parquet](https://foreglass.ai/open-data/parquet/us-bi-olap-tidy-macro-cube.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-bi-olap-tidy-macro-cube.csv) · [Page](https://foreglass.ai/open-data/us-bi-olap-tidy-macro-cube/) |
| `us-treasury-par-yield-curve-pit` | 2,707 | 9 | [Parquet](https://foreglass.ai/open-data/parquet/us-treasury-par-yield-curve-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-treasury-par-yield-curve-pit.csv) · [Page](https://foreglass.ai/open-data/us-treasury-par-yield-curve-pit/) |
| `us-credit-stress-ebp-pit` | 645 | 4 | [Parquet](https://foreglass.ai/open-data/parquet/us-credit-stress-ebp-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-credit-stress-ebp-pit.csv) · [Page](https://foreglass.ai/open-data/us-credit-stress-ebp-pit/) |
| `fed-z1-sector-debt-vintages-pit` | 56 | 10 | [Parquet](https://foreglass.ai/open-data/parquet/fed-z1-sector-debt-vintages-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/fed-z1-sector-debt-vintages-pit.csv) · [Page](https://foreglass.ai/open-data/fed-z1-sector-debt-vintages-pit/) |
| `us-inflation-labor-open-pit` | 321 | 6 | [Parquet](https://foreglass.ai/open-data/parquet/us-inflation-labor-open-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-inflation-labor-open-pit.csv) · [Page](https://foreglass.ai/open-data/us-inflation-labor-open-pit/) |
| `us-derived-macro-stress-sample` | 308 | 4 | [Parquet](https://foreglass.ai/open-data/parquet/us-derived-macro-stress-sample.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-derived-macro-stress-sample.csv) · [Page](https://foreglass.ai/open-data/us-derived-macro-stress-sample/) |
| `us-financial-plumbing-stress-pit` | 322 | 19 | [Parquet](https://foreglass.ai/open-data/parquet/us-financial-plumbing-stress-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-financial-plumbing-stress-pit.csv) · [Page](https://foreglass.ai/open-data/us-financial-plumbing-stress-pit/) |
| `us-labor-slack-weekly-claims-pit` | 394 | 15 | [Parquet](https://foreglass.ai/open-data/parquet/us-labor-slack-weekly-claims-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-labor-slack-weekly-claims-pit.csv) · [Page](https://foreglass.ai/open-data/us-labor-slack-weekly-claims-pit/) |
| `us-sec-bdc-ai-commitments-pit` | 19 | 7 | [Parquet](https://foreglass.ai/open-data/parquet/us-sec-bdc-ai-commitments-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-sec-bdc-ai-commitments-pit.csv) · [Page](https://foreglass.ai/open-data/us-sec-bdc-ai-commitments-pit/) |
| `us-household-balance-sheets-housing-pit` | 148 | 12 | [Parquet](https://foreglass.ai/open-data/parquet/us-household-balance-sheets-housing-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-household-balance-sheets-housing-pit.csv) · [Page](https://foreglass.ai/open-data/us-household-balance-sheets-housing-pit/) |
| `global-macro-supply-chain-starter` | 322 | 26 | [Parquet](https://foreglass.ai/open-data/parquet/global-macro-supply-chain-starter.parquet) · [CSV](https://foreglass.ai/open-data/csv/global-macro-supply-chain-starter.csv) · [Page](https://foreglass.ai/open-data/global-macro-supply-chain-starter/) |
| `us-banking-tail-risk-pit` | 107 | 34 | [Parquet](https://foreglass.ai/open-data/parquet/us-banking-tail-risk-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-banking-tail-risk-pit.csv) · [Page](https://foreglass.ai/open-data/us-banking-tail-risk-pit/) |
| `us-sec-nport-cds-ai-bond-spreads-pit` | 72 | 11 | [Parquet](https://foreglass.ai/open-data/parquet/us-sec-nport-cds-ai-bond-spreads-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-sec-nport-cds-ai-bond-spreads-pit.csv) · [Page](https://foreglass.ai/open-data/us-sec-nport-cds-ai-bond-spreads-pit/) |
| `us-treasury-fiscal-interest-debt-pit` | 310 | 23 | [Parquet](https://foreglass.ai/open-data/parquet/us-treasury-fiscal-interest-debt-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-treasury-fiscal-interest-debt-pit.csv) · [Page](https://foreglass.ai/open-data/us-treasury-fiscal-interest-debt-pit/) |
| `global-credit-financial-crises-cube` | 9,380 | 34 | [Parquet](https://foreglass.ai/open-data/parquet/global-credit-financial-crises-cube.parquet) · [CSV](https://foreglass.ai/open-data/csv/global-credit-financial-crises-cube.csv) · [Page](https://foreglass.ai/open-data/global-credit-financial-crises-cube/) |
| `us-fed-sloos-bank-lending-standards-pit` | 147 | 34 | [Parquet](https://foreglass.ai/open-data/parquet/us-fed-sloos-bank-lending-standards-pit.parquet) · [CSV](https://foreglass.ai/open-data/csv/us-fed-sloos-bank-lending-standards-pit.csv) · [Page](https://foreglass.ai/open-data/us-fed-sloos-bank-lending-standards-pit/) |

## Verification, Brief & Institutional Advisory

- **Verify evidence offline:** `pip install comuvia` ([comuvia.ai/sdk](https://comuvia.ai/sdk))
- **Executive Brief:** [comuvia.ai/brief](https://comuvia.ai/brief)
- **Institutional Advisory Sprints:** Need private portfolio/credit stress modeling, independent verification of a vendor AI claim, or a board-ready architecture decision map? See [comuvia.ai/executive-clarity-sprints](https://comuvia.ai/executive-clarity-sprints).

*Open economic data & model-calibration research only; not investment, legal, or trading advice. Contact: info@comuvia.com.*
