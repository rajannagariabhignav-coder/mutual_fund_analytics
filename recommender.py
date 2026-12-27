
from pathlib import Path
import pandas as pd
import numpy as np

# Project paths
project_path = Path(__file__).resolve().parent
data_path = project_path / "data" / "processed"

# Load datasets
nav_df = pd.read_csv(data_path / "nav_history_cleaned.csv")
fund_master = pd.read_csv(data_path / "fund_master_cleaned.csv")

nav_df["date"] = pd.to_datetime(nav_df["date"])

# Calculate daily returns
nav_df = nav_df.sort_values(["amfi_code", "date"])

nav_df["daily_return"] = (
    nav_df.groupby("amfi_code")["nav"].pct_change()
)

# Calculate Sharpe ratio for each fund
sharpe_results = []

for code, group in nav_df.groupby("amfi_code"):

    returns = group["daily_return"].dropna()

    mean_return = returns.mean()
    std_return = returns.std()

    sharpe = (
        (mean_return / std_return) * np.sqrt(252)
        if std_return != 0 else np.nan
    )

    sharpe_results.append({
        "amfi_code": code,
        "Sharpe_Ratio": sharpe
    })

sharpe_df = pd.DataFrame(sharpe_results)

# Combine fund details and Sharpe ratios
recommendations = fund_master.merge(
    sharpe_df,
    on="amfi_code",
    how="inner"
)

# Risk appetite mapping
risk_mapping = {
    "low": ["Low"],
    "moderate": ["Moderate"],
    "high": ["Moderately High", "High", "Very High"]
}

# Get user input
print("\nMUTUAL FUND RECOMMENDER")
print("----------------------")

risk_input = input(
    "Enter your risk appetite (Low / Moderate / High): "
).strip().lower()

if risk_input not in risk_mapping:
    print("Invalid input. Please enter Low, Moderate, or High.")

else:
    matching_funds = recommendations[
        recommendations["risk_category"].isin(
            risk_mapping[risk_input]
        )
    ]

    top_funds = (
        matching_funds
        .dropna(subset=["Sharpe_Ratio"])
        .sort_values("Sharpe_Ratio", ascending=False)
        .head(3)
    )

    print(f"\nTop 3 recommendations for {risk_input.title()} risk:")

    if top_funds.empty:
        print("No matching funds found.")

    else:
        print(
            top_funds[
                [
                    "scheme_name",
                    "category",
                    "risk_category",
                    "Sharpe_Ratio"
                ]
            ].to_string(index=False)
        )
