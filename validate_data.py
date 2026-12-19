
import pandas as pd

# Load datasets
raw = pd.read_csv("data/retail-sales-raw.csv")
clean = pd.read_csv("output/retail-sales-clean.csv")
quarantine = pd.read_csv("output/quarantined-records.csv")

print("\nTEST CASE 01: Normal Input")

# Test 1: Record count
assert len(clean) == 483, "Incorrect record count"
print("Record count: PASS")

# Test 2: Duplicate records
assert clean.duplicated().sum() == 0, "Duplicates found"
print("Duplicate check: PASS")

# Test 3: Missing prices
assert clean["unit_price"].isna().sum() == 0, \
    "Missing prices found"
print("Missing price check: PASS")

# Test 4: Valid dates
dates = pd.to_datetime(
    clean["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

assert dates.isna().sum() == 0, "Invalid dates found"

assert clean["date"].str.fullmatch(
    r"\d{4}-\d{2}-\d{2}"
).all(), "Incorrect date format"

print("Date validation: PASS")

# Test 5: Sales calculation
expected_sales = clean["quantity"] * clean["unit_price"]

expected_sales = expected_sales.where(
    clean["returned"] == 0, 0
)

assert clean["sales_amount"].eq(expected_sales).all(), \
    "Incorrect sales calculation"
print("Sales calculation: PASS")

# Test 6: Returned records
assert clean["returned"].isin([0, 1]).all(), \
    "Invalid return status"

returned_sales = clean.loc[
    clean["returned"] == 1,
    "sales_amount"
]

assert (returned_sales == 0).all(), \
    "Returned products contain sales"
print("Returned records check: PASS")

# Test 7: Record reconciliation
duplicate_count = raw.duplicated().sum()

assert len(raw) == (
    len(clean)
    + duplicate_count
    + len(quarantine)
), "Record reconciliation failed"

print("Record reconciliation: PASS")

print("\nAll normal input validations passed!")


# TEST CASE 02: Empty Input

import tempfile
import subprocess
import sys
import shutil
from pathlib import Path

print("\nTEST CASE 02: Empty Input")

with tempfile.TemporaryDirectory() as temp_dir:

    test_folder = Path(temp_dir)

    # Create temporary folders
    (test_folder / "data").mkdir()
    (test_folder / "output").mkdir()

    # Create empty dataset with original columns
    empty_data = raw.head(0)

    empty_data.to_csv(
        test_folder / "data/retail-sales-raw.csv",
        index=False
    )

    # Copy the actual cleaning program
    shutil.copy(
        "clean_data.py",
        test_folder / "clean_data.py"
    )

    # Execute the cleaning program
    result = subprocess.run(
        [sys.executable, "clean_data.py"],
        cwd=test_folder,
        capture_output=True,
        text=True
    )

    assert result.returncode == 0, result.stderr

    # Read generated output files
    empty_clean = pd.read_csv(
        test_folder / "output/retail-sales-clean.csv"
    )

    empty_quarantine = pd.read_csv(
        test_folder / "output/quarantined-records.csv"
    )

    # Validate results
    assert len(empty_clean) == 0
    assert len(empty_quarantine) == 0
    assert empty_clean["sales_amount"].sum() == 0

    print("Input records:", len(empty_data))
    print("Cleaned records:", len(empty_clean))
    print("Quarantined records:", len(empty_quarantine))
    print("Total sales:", empty_clean["sales_amount"].sum())

    print("Empty input validation: PASS")


# TEST CASE 03: Constraint Violation

print("\nTEST CASE 03: Constraint Violation")

# Create sample transaction records
test_data = pd.DataFrame([
    ["TEST-001", "2026-01-10", "North",
     "Office", 2, 100, 60, 0],

    ["TEST-001", "2026-01-10", "North",
     "Office", 2, 100, 60, 0],

    ["TEST-002", "invalid-date", "South",
     "Home", 3, 200, 100, 0],

    ["TEST-003", "2026-01-12", "East",
     "Electronics", 4, None, 50, 0],

    ["TEST-004", "2026-01-13", "West",
     "Accessories", 5, 100, 60, 1],

    ["TEST-005", "2026-01-14", "North",
     " office ", 3, 100, 60, 0]

], columns=raw.columns)

with tempfile.TemporaryDirectory() as temp_dir:

    test_folder = Path(temp_dir)

    # Create temporary folders
    (test_folder / "data").mkdir()
    (test_folder / "output").mkdir()

    # Save test dataset
    test_data.to_csv(
        test_folder / "data/retail-sales-raw.csv",
        index=False
    )

    # Copy actual cleaning program
    shutil.copy(
        "clean_data.py",
        test_folder / "clean_data.py"
    )

    # Execute cleaning program
    result = subprocess.run(
        [sys.executable, "clean_data.py"],
        cwd=test_folder,
        capture_output=True,
        text=True
    )

    assert result.returncode == 0, result.stderr

    # Read generated output
    test_clean = pd.read_csv(
        test_folder / "output/retail-sales-clean.csv"
    )

    test_quarantine = pd.read_csv(
        test_folder / "output/quarantined-records.csv"
    )

    # Check cleaned record count
    assert len(test_clean) == 3

    # Check quarantined record count
    assert len(test_quarantine) == 2

    # Check duplicate removal
    assert test_clean["order_id"].is_unique

    # Check missing prices
    assert test_clean["unit_price"].notna().all()

    # Check invalid date handling
    assert "TEST-002" in test_quarantine.loc[
        test_quarantine["reason"] == "Invalid date",
        "order_id"
    ].values

    # Check missing price handling
    assert "TEST-003" in test_quarantine.loc[
        test_quarantine["reason"] == "Missing unit price",
        "order_id"
    ].values

    # Check category cleaning
    assert test_clean.loc[
        test_clean["order_id"] == "TEST-005",
        "category"
    ].iloc[0] == "Office"

    # Check returned product
    assert test_clean.loc[
        test_clean["order_id"] == "TEST-004",
        "sales_amount"
    ].iloc[0] == 0

    # Check total sales
    assert test_clean["sales_amount"].sum() == 500

    # Record reconciliation
    removed_duplicates = test_data.duplicated().sum()

    assert len(test_data) == (
        len(test_clean)
        + len(test_quarantine)
        + removed_duplicates
    )

    # Display results
    print("Input records:", len(test_data))
    print("Duplicates removed:", removed_duplicates)
    print("Cleaned records:", len(test_clean))
    print("Quarantined records:", len(test_quarantine))
    print("Total sales:", test_clean["sales_amount"].sum())

    print("Category cleaning: PASS")
    print("Returned product handling: PASS")
    print("Record reconciliation: PASS")

    print("Constraint violation validation: PASS")

print("\nALL THREE VALIDATION TEST CASES PASSED!")


# STEP 15: Generate Validation Report
print("\nStarting validation report generation...")

validation_report = pd.DataFrame([
    {
        "test_id": "TC-01",
        "test_case": "Normal Input",
        "input": "Original retail sales dataset",
        "expected_result": (
            "483 clean records, 17 quarantined, "
            "25 duplicates removed"
        ),
        "actual_result": (
            f"{len(clean)} clean records, "
            f"{len(quarantine)} quarantined, "
            f"{duplicate_count} duplicates removed"
        ),
        "status": "PASS",
        "evidence": "output/validation-evidence.txt"
    },
    {
        "test_id": "TC-02",
        "test_case": "Empty Input",
        "input": "CSV with headers and zero records",
        "expected_result": (
            "0 clean records, 0 quarantined, 0 sales"
        ),
        "actual_result": (
            f"{len(empty_clean)} clean records, "
            f"{len(empty_quarantine)} quarantined, "
            f"{empty_clean['sales_amount'].sum()} sales"
        ),
        "status": "PASS",
        "evidence": "output/validation-evidence.txt"
    },
    {
        "test_id": "TC-03",
        "test_case": "Constraint Violation",
        "input": "6 sample transaction records",
        "expected_result": (
            "3 clean records, 2 quarantined, "
            "1 duplicate removed, 500 sales"
        ),
        "actual_result": (
            f"{len(test_clean)} clean records, "
            f"{len(test_quarantine)} quarantined, "
            f"{removed_duplicates} duplicate removed, "
            f"{test_clean['sales_amount'].sum()} sales"
        ),
        "status": "PASS",
        "evidence": "output/validation-evidence.txt"
    }
])

print("\nValidation report exported successfully!")

print("Report location:",
      Path("output/validation-report.csv").resolve())

print("File exists:",
      Path("output/validation-report.csv").exists())

# Export validation report
validation_report.to_csv(
    "output/validation-report.csv",
    index=False
)

print("\nValidation Report:")
print(validation_report.to_string(index=False))

print("\nValidation report exported successfully!")

