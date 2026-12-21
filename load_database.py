
import pandas as pd
import os
import sqlite3
from sqlalchemy import create_engine, event

DB_PATH = "bluestock_mf.db"
PROCESSED_DIR = "data/processed"

# Create a fresh database when this script is run
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

# Step 1: Create database using schema.sql
connection = sqlite3.connect(DB_PATH)

with open("schema.sql", "r", encoding="utf-8") as file:
    connection.executescript(file.read())

connection.close()

# Step 2: Connect using SQLAlchemy
engine = create_engine(f"sqlite:///{DB_PATH}")

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def load_csv(filename):
    path = os.path.join(PROCESSED_DIR, filename)
    return pd.read_csv(path)


# Step 3: Load cleaned datasets
fund = load_csv("fund_master_cleaned.csv")
nav = load_csv("nav_history_cleaned.csv")
transactions = load_csv("investor_transactions_cleaned.csv")
performance = load_csv("scheme_performance_cleaned.csv")
aum = load_csv("aum_by_fund_house_cleaned.csv")

sip = load_csv("monthly_sip_inflows_cleaned.csv")
category = load_csv("category_inflows_cleaned.csv")
folios = load_csv("industry_folio_count_cleaned.csv")
holdings = load_csv("portfolio_holdings_cleaned.csv")
benchmark = load_csv("benchmark_indices_cleaned.csv")


# Step 4: Prepare date columns
date_columns = {
    "nav": ("date", nav),
    "transactions": ("transaction_date", transactions),
    "aum": ("date", aum),
    "holdings": ("portfolio_date", holdings),
    "benchmark": ("date", benchmark)
}

all_dates = []

for name, (column, df) in date_columns.items():
    df[column] = pd.to_datetime(df[column], errors="coerce")
    all_dates.extend(df[column].dropna().dt.strftime("%Y-%m-%d").tolist())


# Step 5: Create date dimension
unique_dates = sorted(set(all_dates))

dim_date = pd.DataFrame({"full_date": unique_dates})

date_values = pd.to_datetime(dim_date["full_date"])

dim_date["date_key"] = date_values.dt.strftime("%Y%m%d").astype(int)
dim_date["year"] = date_values.dt.year
dim_date["month"] = date_values.dt.month
dim_date["quarter"] = date_values.dt.quarter

dim_date = dim_date[
    ["date_key", "full_date", "year", "month", "quarter"]
]

date_lookup = dict(
    zip(dim_date["full_date"], dim_date["date_key"])
)


def add_date_key(df, column):
    df = df.copy()
    date_text = pd.to_datetime(df[column]).dt.strftime("%Y-%m-%d")
    df["date_key"] = date_text.map(date_lookup)
    df = df.drop(columns=[column])
    return df


# Step 6: Load dimension tables
fund["launch_date"] = pd.to_datetime(
    fund["launch_date"], errors="coerce"
).dt.strftime("%Y-%m-%d")

fund.to_sql("dim_fund", engine, if_exists="append", index=False)
dim_date.to_sql("dim_date", engine, if_exists="append", index=False)

print("Dimension tables loaded.")


# Step 7: Load fact tables

# NAV fact
fact_nav = add_date_key(nav, "date")
fact_nav = fact_nav[["amfi_code", "date_key", "nav"]]

fact_nav.to_sql(
    "fact_nav", engine, if_exists="append", index=False
)


# Transaction fact
fact_transactions = add_date_key(
    transactions, "transaction_date"
)

fact_transactions.to_sql(
    "fact_transactions", engine, if_exists="append", index=False
)



# Performance fact
performance["expense_ratio_anomaly"] = (
    performance["expense_ratio_anomaly"].astype(int)
)

performance_columns = [
    "amfi_code",
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating",
    "risk_grade",
    "expense_ratio_anomaly"
]

fact_performance = performance[performance_columns]

fact_performance.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)


# Load AUM fact table
aum["date_key"] = pd.to_datetime(aum["date"]).dt.strftime("%Y%m%d").astype(int)

fact_aum = aum[[
    "date_key",
    "fund_house",
    "aum_crore",
    "num_schemes"
]]

fact_aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)

print("AUM fact table loaded.")
# Step 8: Load remaining supporting datasets

sip.to_sql(
    "monthly_sip_inflows", engine, if_exists="replace", index=False
)

category.to_sql(
    "category_inflows", engine, if_exists="replace", index=False
)

folios.to_sql(
    "industry_folio_count", engine, if_exists="replace", index=False
)

holdings.to_sql(
    "portfolio_holdings", engine, if_exists="replace", index=False
)

benchmark.to_sql(
    "benchmark_indices", engine, if_exists="replace", index=False
)

print("Supporting tables loaded.")


# Step 9: Verify table row counts
tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "monthly_sip_inflows",
    "category_inflows",
    "industry_folio_count",
    "portfolio_holdings",
    "benchmark_indices"
]

print("\nDATABASE TABLE VERIFICATION")
print("---------------------------")

with engine.connect() as conn:
    for table in tables:
        result = conn.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table}"
        )
        print(f"{table}: {result.scalar()} rows")

    fk_errors = conn.exec_driver_sql(
        "PRAGMA foreign_key_check"
    ).fetchall()

    print("\nForeign key errors:", len(fk_errors))

engine.dispose()

print("\nSQLite database created successfully!")
