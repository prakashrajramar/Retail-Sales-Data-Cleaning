🛒 Retail Sales Data Cleaning and Validation

 📌 Project Overview

This project focuses on cleaning, preprocessing and validating retail transaction records using Python and Pandas. The objective is to transform raw transaction data into a reliable dataset suitable for further business analysis.

 🎯 Project Objectives

- Remove exact duplicate transactions.
- Identify and quarantine invalid dates.
- Handle missing unit prices.
- Standardize category names.
- Calculate sales amounts.
- Handle returned transactions.
- Generate quality logs and validation reports.
- Preserve the original dataset.

 🛠️ Technologies Used

- Python
- Pandas
- OpenPyXL
- Visual Studio Code
- Git and GitHub

 📂 Project Structure

text
Retail-Sales-Data-Cleaning/
├── data/
│   ├── retail-sales-raw.csv
│   └── data-dictionary.xlsx
├── output/
│   ├── retail-sales-clean.csv
│   ├── quarantined-records.csv
│   ├── quality-log.csv
│   ├── validation-report.csv
│   └── validation-evidence.txt
├── clean_data.py
├── validate_data.py
├── validation-template.csv
├── requirements.txt
├── .gitignore
└── README.md


 🔄 Project Workflow

mermaid
flowchart TD
    A[Raw Dataset - 525 Records] --> B[Data Inspection]
    B --> C[Remove 25 Exact Duplicates]
    C --> D[Date and Price Validation]
    D --> E[Category Standardization]
    D --> Q[17 Quarantined Records]
    E --> F[Sales Calculation]
    F --> G[483 Cleaned Records]
    G --> H[Validation Testing]
    H --> I[Final Reports]

  


 🧹 Data Cleaning Methodology

| Step              | Methodology                                             |
| ----------------- | ------------------------------------------------------- |
| Data Inspection   | Examine dataset structure and missing values            |
| Duplicate Removal | Remove exact duplicates and retain the first occurrence |
| Date Validation   | Parse dates and quarantine invalid records              |
| Missing Prices    | Quarantine records with missing unit prices             |
| Category Cleaning | Remove whitespace and standardize capitalization        |
| Sales Calculation | Multiply quantity by unit price                         |
| Return Handling   | Assign zero sales to returned transactions              |
| Data Export       | Generate cleaned data and quality reports               |



 📊 Data Cleaning Results


| Metric                     |  Result |
| -------------------------- | ------: |
| Original records           |     525 |
| Exact duplicates removed   |      25 |
| Invalid dates quarantined  |      10 |
| Missing prices quarantined |       7 |
| Total quarantined records  |      17 |
| Final cleaned records      |     483 |
| Returned transactions      |      39 |
| Non-returned transactions  |     444 |
| Total sales amount         | 699,180 |
| Data retention rate        |     92% |
| Record reconciliation      |    PASS |

 📈 Category-wise Distribution

| Category    | Records |
| ----------- | ------: |
| Electronics |     129 |
| Home        |     125 |
| Office      |     116 |
| Accessories |     113 |
| **Total**   | **483** |

 💰 Sales Calculation

Sales Amount = Quantity × Unit Price

For returned transactions, the sales amount is set to zero.

🔍 Record Reconciliation

text
Original Records = Cleaned + Duplicates + Quarantined

525 = 483 + 25 + 17

Reconciliation Status: PASS


 🧪 Validation Testing

| Test ID | Test Case            | Expected Result                                | Actual Result            | Status |
| ------- | -------------------- | ---------------------------------------------- | ------------------------ | ------ |
| TC-01   | Normal Input         | 483 clean records                              | 483 clean records        | ✅ PASS |
| TC-02   | Empty Input          | 0 records and 0 sales                          | 0 records and 0 sales    | ✅ PASS |
| TC-03   | Constraint Violation | 3 clean, 2 quarantined, 1 duplicate, 500 sales | Expected results matched | ✅ PASS |

All three validation test cases passed successfully.

 🚀 Installation and Execution

Create a virtual environment

```powershell
python -m venv .venv
```

 Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

 Install dependencies

```powershell
python -m pip install -r requirements.txt
```

 Run data cleaning

```powershell
python clean_data.py
```

 Run validation testing

```powershell
python validate_data.py
```

 Generate validation evidence

```powershell
python -u validate_data.py 2>&1 | Tee-Object -FilePath output/validation-evidence.txt
```

 📁 Output Files

| File                    | Description                            |
| ----------------------- | -------------------------------------- |
| retail-sales-clean.csv  | Final cleaned dataset                  |
| quarantined-records.csv | Invalid records with rejection reasons |
| quality-log.csv         | Data quality metrics                   |
| validation-report.csv   | Expected and actual test results       |
| validation-evidence.txt | Validation execution evidence          |

 📋 Assumptions

- Only exact duplicate transactions are automatically removed.
- Missing unit prices are not estimated.
- Returned transactions contribute zero sales.
- Invalid dates are handled before missing price checks.
- The original dataset remains unchanged.

 ⚠️ Limitations

- Quarantined records require manual investigation.
- Missing prices cannot be recovered without additional information.
- The program is designed for the supplied dataset structure.
- Sales amount represents sales revenue rather than net profit.
- Empty input testing covers a header-only CSV.
- Additional business constraints may require further validation.

 🏆 Conclusion

The retail transaction dataset was successfully cleaned and validated. A total of 483 valid records were retained from 525 original records, achieving a 92% data retention rate.

This project demonstrates practical skills in Python programming, data preprocessing, data quality management, validation testing and reproducible data analysis.

 👨‍💻 Author

Prakashraj R

B.Tech — Artificial Intelligence and Data Science

Aspiring Data Science Engineer

---

⭐ Retail Sales Data Cleaning and Validation Project
