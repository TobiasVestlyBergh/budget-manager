# Personal Budget Manager

## Description

This is a simple budget manager made in Python. You can add income and expenses, see transactions and check your balance. For Practice 2, I used pandas to analyse, filter and export transactions from CSV files.

## Setup

Open the budget-manager folder in VS Code. You need Python and pandas installed.

```powershell
python -m pip install pandas
```

## How to Run

Add a transaction:

```powershell
python src/budget_manager/cli.py add T003 2026-11-24 expense food 20 EUR
```

See transactions and balance:

```powershell
python src/budget_manager/cli.py list
python src/budget_manager/cli.py summary
```

Analyse transactions:

```powershell
python src/budget_manager/reports.py analyze data/sample_transactions.csv
```

Filter transactions:

```powershell
python src/budget_manager/reports.py analyze data/sample_transactions.csv --month 2026-11 --category food
```

Export reports:

```powershell
python src/budget_manager/reports.py export data/sample_transactions.csv
```

The exported CSV files are saved in the reports folder.

If the reports already exist, the program cancels the export to avoid overwriting files. Move or rename the old reports before exporting again.

## Data and Validation

I included 20 valid transactions from October and November and a separate CSV with invalid transactions.

The program checks:

- All six required columns.
- Missing and duplicate IDs.
- Valid dates.
- Income or expense.
- Categories: food, transport, housing, salary and other.
- Positive and finite amounts.
- Currencies: EUR and USD.

Invalid rows are excluded from the calculations and the program explains what is wrong. The first valid transaction is kept when there are duplicate IDs. The original CSV is not changed during validation.

The program also handles missing files, missing columns and empty datasets.

## Testing

I included eight automated tests:

- Normal summary.
- Filtering transactions.
- Transactions without expenses.
- Invalid CSV transactions.
- Export and read back of both reports, including category percentages.
- Invalid calendar date.
- Invalid saved JSON transaction.
- Valid saved JSON transactions.

All eight tests passed.

Run the tests with:

```powershell
python src/budget_manager/test_analysis.py
python src/budget_manager/test_validation.py
```

## Results and Interpretation

The EUR income was 2200 EUR and expenses were 1450 EUR, which gives a balance of 750 EUR.

Housing was the biggest EUR expense with 800 EUR, which was 55.17% of the total EUR expenses.

I used `groupby()` to group transactions by month and currency. The balance is calculated by taking income minus expenses.

The category percentage is calculated by dividing the category expenses by the total expenses in the same currency and multiplying by 100. If there are no expenses, the program shows N/A.

Invalid transactions are removed from the analysis before calculating the results. Different currencies are calculated separately.

## Known Limitations

The sample data is made for testing and does not represent real spending.

The program only supports specific categories and currencies. The original budget manager uses JSON, while the pandas analysis uses a separate CSV file.

## Submission

Commit ID: e14ef30d2ff16cdc5e905b1654d0995da2e79019
