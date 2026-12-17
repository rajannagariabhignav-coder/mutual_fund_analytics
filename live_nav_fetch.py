
import requests
import pandas as pd
import os

output_folder = "data/Raw"
os.makedirs(output_folder, exist_ok=True)

schemes = {
    119018: "HDFC Large Cap",
    119598: "SBI Large Cap",
    120586: "ICICI Prudential Large Cap",
    118632: "Nippon India Large Cap",
    120465: "Axis Large Cap",
    120152: "Kotak Large Cap"
}

all_nav_data = []

for code, name in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    result = response.json()

    nav_data = pd.DataFrame(result["data"])
    nav_data["date"] = pd.to_datetime(
        nav_data["date"], format="%d-%m-%Y"
    )
    nav_data["nav"] = pd.to_numeric(nav_data["nav"])

    nav_data["scheme_code"] = code
    nav_data["scheme_name"] = result["meta"]["scheme_name"]

    nav_data.to_csv(
        f"{output_folder}/nav_{code}.csv",
        index=False
    )

    all_nav_data.append(nav_data)

    print(f"Downloaded: {name} | Rows: {len(nav_data)}")

combined = pd.concat(all_nav_data, ignore_index=True)

combined.to_csv(
    f"{output_folder}/live_nav_all_schemes.csv",
    index=False
)

print("\nTotal NAV records:", len(combined))
print("All 6 schemes downloaded successfully!")
