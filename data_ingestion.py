
import pandas as pd
import os

# Folder containing all CSV files
data_folder = "data/Raw"

# Get all CSV files
csv_files = [file for file in os.listdir(data_folder) if file.endswith(".csv")]

print("Total CSV files found:", len(csv_files))

# Load and inspect each CSV
for file in csv_files:
    file_path = os.path.join(data_folder, file)

    print("\n" + "=" * 60)
    print("FILE NAME:", file)
    print("=" * 60)

    df = pd.read_csv(file_path)

    # Dataset shape
    print("\nShape (Rows, Columns):")
    print(df.shape)

    # Data types
    print("\nColumn Data Types:")
    print(df.dtypes)

    # First 5 rows
    print("\nFirst 5 Rows:")
    print(df.head())

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate rows
    print("\nDuplicate Rows:", df.duplicated().sum())

print("\nData ingestion completed successfully!")
