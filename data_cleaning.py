
import pandas as pd
import glob
import os

RAW_DIR = "data/Raw"
PROCESSED_DIR = "data/processed"

os.makedirs(PROCESSED_DIR, exist_ok=True)


def load_csv(pattern):
    files = glob.glob(os.path.join(RAW_DIR, pattern))

    if not files:
        raise FileNotFoundError(f"File not found: {pattern}")

    return pd.read_csv(files[0])


def save_csv(df, filename):
    path = os.path.join(PROCESSED_DIR, filename)
    df.to_csv(path, index=False)
    print(f"{filename}: {len(df)} rows saved")


# 1. NAV HISTORY
nav = load_csv("*02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

nav = nav.drop_duplicates(subset=["amfi_code", "date"])
nav = nav.sort_values(["amfi_code", "date"])

nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

nav = nav.dropna(subset=["date", "nav"])
nav = nav[nav["nav"] > 0]

save_csv(nav, "nav_history_cleaned.csv")


# 2. INVESTOR TRANSACTIONS
transactions = load_csv("*08_investor_transactions.csv")

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"], errors="coerce"
)

transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"], errors="coerce"
)

# Standardise transaction types
type_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "redemption": "Redemption"
}

transactions["transaction_type"] = (
    transactions["transaction_type"]
    .str.strip()
    .str.lower()
    .map(type_mapping)
)

transactions["kyc_status"] = (
    transactions["kyc_status"].str.strip().str.title()
)

transactions = transactions.drop_duplicates()
transactions = transactions.dropna(
    subset=["transaction_date", "amount_inr", "transaction_type"]
)

transactions = transactions[
    (transactions["amount_inr"] > 0)
    & transactions["kyc_status"].isin(["Verified", "Pending"])
]

save_csv(transactions, "investor_transactions_cleaned.csv")


# 3. SCHEME PERFORMANCE
performance = load_csv("*07_scheme_performance.csv")

performance_numeric = [
    "return_1yr_pct", "return_3yr_pct", "return_5yr_pct",
    "benchmark_3yr_pct", "alpha", "beta", "sharpe_ratio",
    "sortino_ratio", "std_dev_ann_pct", "max_drawdown_pct",
    "aum_crore", "expense_ratio_pct", "morningstar_rating"
]

for col in performance_numeric:
    performance[col] = pd.to_numeric(
        performance[col], errors="coerce"
    )

performance["expense_ratio_anomaly"] = (
    (performance["expense_ratio_pct"] < 0.1)
    | (performance["expense_ratio_pct"] > 2.5)
)

performance = performance.drop_duplicates()

save_csv(performance, "scheme_performance_cleaned.csv")


# 4. FUND MASTER
fund = load_csv("*01_fund_master.csv")

fund["launch_date"] = pd.to_datetime(
    fund["launch_date"], errors="coerce"
)

fund["amfi_code"] = pd.to_numeric(
    fund["amfi_code"], errors="coerce"
)

fund = fund.drop_duplicates(subset=["amfi_code"])
fund = fund.dropna(subset=["amfi_code", "launch_date"])

save_csv(fund, "fund_master_cleaned.csv")


# 5. AUM BY FUND HOUSE
aum = load_csv("*03_aum_by_fund_house.csv")

aum["date"] = pd.to_datetime(aum["date"], errors="coerce")

for col in ["aum_lakh_crore", "aum_crore", "num_schemes"]:
    aum[col] = pd.to_numeric(aum[col], errors="coerce")

aum = aum.drop_duplicates()
aum = aum.dropna()

save_csv(aum, "aum_by_fund_house_cleaned.csv")


# 6. MONTHLY SIP INFLOWS
sip = load_csv("*04_monthly_sip_inflows.csv")

sip["month"] = pd.to_datetime(
    sip["month"], format="%Y-%m", errors="coerce"
)

sip_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for col in sip_columns:
    sip[col] = pd.to_numeric(sip[col], errors="coerce")

# Keep the 12 expected missing YoY values as NaN.
sip = sip.drop_duplicates(subset=["month"])
sip = sip.dropna(subset=["month"])

save_csv(sip, "monthly_sip_inflows_cleaned.csv")


# 7. CATEGORY INFLOWS
category = load_csv("*05_category_inflows.csv")

category["month"] = pd.to_datetime(
    category["month"], format="%Y-%m", errors="coerce"
)

category["net_inflow_crore"] = pd.to_numeric(
    category["net_inflow_crore"], errors="coerce"
)

category = category.drop_duplicates()
category = category.dropna()

save_csv(category, "category_inflows_cleaned.csv")


# 8. INDUSTRY FOLIO COUNT
folios = load_csv("*06_industry_folio_count.csv")

folios["month"] = pd.to_datetime(
    folios["month"], format="%Y-%m", errors="coerce"
)

folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for col in folio_columns:
    folios[col] = pd.to_numeric(folios[col], errors="coerce")

folios = folios.drop_duplicates()
folios = folios.dropna()

save_csv(folios, "industry_folio_count_cleaned.csv")


# 9. PORTFOLIO HOLDINGS
holdings = load_csv("*09_portfolio_holdings.csv")

holdings["portfolio_date"] = pd.to_datetime(
    holdings["portfolio_date"], errors="coerce"
)

for col in ["weight_pct", "market_value_cr", "current_price_inr"]:
    holdings[col] = pd.to_numeric(holdings[col], errors="coerce")

holdings = holdings.drop_duplicates()
holdings = holdings.dropna()

holdings = holdings[
    (holdings["weight_pct"] >= 0)
    & (holdings["market_value_cr"] >= 0)
    & (holdings["current_price_inr"] > 0)
]

save_csv(holdings, "portfolio_holdings_cleaned.csv")


# 10. BENCHMARK INDICES
benchmark = load_csv("*10_benchmark_indices.csv")

benchmark["date"] = pd.to_datetime(
    benchmark["date"], errors="coerce"
)

benchmark["close_value"] = pd.to_numeric(
    benchmark["close_value"], errors="coerce"
)

benchmark = benchmark.drop_duplicates(
    subset=["date", "index_name"]
)

benchmark = benchmark.dropna(
    subset=["date", "index_name", "close_value"]
)

benchmark = benchmark[benchmark["close_value"] > 0]

save_csv(benchmark, "benchmark_indices_cleaned.csv")


print("\n================================")
print("ALL 10 DATASETS CLEANED")
print("================================")
