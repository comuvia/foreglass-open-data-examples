# Read ForeGlass direct-originator CSV directly in R (zero API keys)
url <- "https://foreglass.ai/open-data/csv/us-minsky-keen-macro-dynamics-cube.csv"
df <- read.csv(url, stringsAsFactors = FALSE)
cat("Rows:", nrow(df), "Latest quarter:", tail(df$quarter, 1), "\n")
print(tail(df[, c('quarter', 'private_debt_to_gdp_pct', 'private_credit_impulse_pp', 'unemployment_rate_pct')], 6))
