import pandas as pd

# Load dataset
df = pd.read_csv("data/retail-sales-raw.csv")

# Display first five records
print("\nFirst five records:")
print(df.head())

# Check rows and columns
print("\nDataset shape:")
print(df.shape)

# Check column names
print("\nColumn names:")
print(df.columns)

# Check data types
print("\nDataset information:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Identify duplicate order IDs
print("\nDuplicate Order IDs:")

duplicate_ids = df[df.duplicated(
    subset=["order_id"], keep=False
)]

print(duplicate_ids)

# Count exact duplicate records
duplicate_count = df.duplicated().sum()

print("\nTotal exact duplicates:", duplicate_count)

# Remove exact duplicates
before_count = len(df)

df = df.drop_duplicates(keep="first")

after_count = len(df)

# Display results
print("\nBefore cleaning:", before_count)
print("After cleaning:", after_count)
print("Removed duplicates:", before_count - after_count)

# Convert date column
df["parsed_date"] = pd.to_datetime(
    df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Identify invalid dates
invalid_dates = df[df["parsed_date"].isnull()]

print("\nInvalid date records:")
print(invalid_dates)

print("\nTotal invalid dates:", len(invalid_dates))

# Quarantine invalid records
quarantined_dates = invalid_dates.copy()
quarantined_dates["reason"] = "Invalid date"

# Keep valid records
df = df[df["parsed_date"].notna()].copy()

print("\nRemaining valid records:", len(df))

# Identify missing unit prices
missing_prices = df[df["unit_price"].isnull()]

print("\nMissing price records:")
print(missing_prices)

print("\nTotal missing prices:", len(missing_prices))

# Quarantine missing price records
quarantined_prices = missing_prices.copy()

quarantined_prices["reason"] = "Missing unit price"

# Keep records with valid prices
df = df[df["unit_price"].notna()].copy()

print("\nRemaining valid records:", len(df))

# Display categories before cleaning
print("\nCategories before cleaning:")
print(df["category"].unique())

# Remove unnecessary spaces
df["category"] = df["category"].str.strip()

# Standardize capitalization
df["category"] = df["category"].str.title()

# Display categories after cleaning
print("\nCategories after cleaning:")
print(df["category"].unique())

# Display category-wise record count
print("\nCategory-wise record count:")
print(df["category"].value_counts())

# Calculate sales amount
df["sales_amount"] = (
    df["quantity"] * df["unit_price"]
)

# Set sales amount to zero for returned products
df.loc[df["returned"] == 1, "sales_amount"] = 0

# Display sales records
print("\nSales amount calculation:")

print(df[[
    "order_id",
    "quantity",
    "unit_price",
    "returned",
    "sales_amount"
]].head(10))

# Count returned and non-returned records
print("\nReturned records:",
      (df["returned"] == 1).sum())

print("Non-returned records:",
      (df["returned"] == 0).sum())

# Calculate total sales
total_sales = df["sales_amount"].sum()

print("\nTotal sales amount:", total_sales)


# Format validated dates
df["date"] = df["parsed_date"].dt.strftime("%Y-%m-%d")

# Remove temporary date column
df = df.drop(columns=["parsed_date"])

# Export cleaned dataset
df.to_csv(
    "output/retail-sales-clean.csv",
    index=False
)

# Combine quarantined records
quarantined_records = pd.concat(
    [quarantined_dates, quarantined_prices],
    ignore_index=True
)

# Remove temporary date column
quarantined_records = quarantined_records.drop(
    columns=["parsed_date"]
)

# Export quarantined records
quarantined_records.to_csv(
    "output/quarantined-records.csv",
    index=False
)

# Display results
print("\nExport completed successfully!")

print("Cleaned records:", len(df))

print("Quarantined records:", len(quarantined_records))

reconciled_count = (
    len(df)
    + duplicate_count
    + len(quarantined_records)
)

if reconciled_count == before_count:
    reconciliation_status = "PASS"
else:
    reconciliation_status = "FAIL"

print("\nReconciliation status:",
      reconciliation_status)

#create quality log
quality_log = pd.DataFrame({
    "metric": [
        "Original records",
        "Exact duplicates removed",
        "Invalid dates quarantined",
        "Missing prices quarantined",
        "Total quarantined records",
        "Final cleaned records",
        "Returned records",
        "Non-returned records",
        "Total sales amount",
        "Reconciliation status"
    ],
    "value": [
        before_count,
        duplicate_count,
        len(quarantined_dates),
        len(quarantined_prices),
        len(quarantined_records),
        len(df),
        (df["returned"] == 1).sum(),
        (df["returned"] == 0).sum(),
        total_sales,
        reconciliation_status
    ]
})
#export quality log
quality_log.to_csv(
    "output/quality-log.csv",
    index=False
)

print("\nQuality Log:")
print(quality_log)

print("\nQuality log exported successfully!")