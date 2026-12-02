-- Query ForeGlass Open Data directly from DuckDB CLI (no API key required)
SELECT period_date, private_debt_to_gdp_pct, private_credit_impulse_pp, unemployment_rate_pct
FROM read_parquet('https://foreglass.ai/open-data/parquet/us-minsky-keen-macro-dynamics-cube.parquet')
ORDER BY period_date DESC
LIMIT 12;
