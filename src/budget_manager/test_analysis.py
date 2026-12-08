import pandas as pd

from analysis import validate_file, prepare_data, filter_data
from analysis import overview, monthly_summary, category_ranking


data = prepare_data(validate_file("data/sample_transactions.csv"))


# Test 1 - Normal summary
summary = overview(data)

eur = summary.loc[summary["currency"] == "EUR"]
usd = summary.loc[summary["currency"] == "USD"]

assert len(data) == 20
assert eur["income"].iloc[0] == 2200
assert eur["expenses"].iloc[0] == 1450
assert eur["balance"].iloc[0] == 750
assert usd["balance"].iloc[0] == 800

print("Test 1 passed - Normal summary")


# Test 2 - Filter
filtered = filter_data(data, "2026-11", "food")

assert len(filtered) == 3
assert filtered.loc[
    filtered["currency"] == "EUR", "expenses"
].sum() == 200
assert filtered.loc[
    filtered["currency"] == "USD", "expenses"
].sum() == 200

print("Test 2 passed - Filter")


# Test 3 - No expenses
income_only = data.loc[data["kind"] == "income"]

assert income_only["expenses"].sum() == 0
assert len(category_ranking(income_only)) == 0

print("Test 3 passed - No expenses")


# Test 4 - Invalid transactions
valid = validate_file("data/invalid_transactions.csv")

assert len(valid) == 1
assert valid.iloc[0]["id"] == "T201"
assert valid.iloc[0]["amount"] == 50

print("Test 4 passed - Invalid transactions")


# Test 5 - Export and read back
monthly = monthly_summary(data)

monthly.to_csv("reports/monthly_summary.csv", index=False)

reloaded = pd.read_csv(
    "reports/monthly_summary.csv",
    sep=",",
    encoding="utf-8"
)

assert reloaded.shape == (4, 5)
assert list(reloaded.columns) == [
    "month", "currency", "income", "expenses", "balance"
]

october_eur = reloaded.loc[
    (reloaded["month"] == "2026-10") &
    (reloaded["currency"] == "EUR")
]

assert october_eur["balance"].iloc[0] == 425

ranking = category_ranking(data)

ranking.to_csv("reports/category_ranking.csv", index=False)

reloaded_ranking = pd.read_csv("reports/category_ranking.csv")

housing = reloaded_ranking.loc[
    (reloaded_ranking["currency"] == "EUR") &
    (reloaded_ranking["category"] == "housing")
]

assert housing["expenses"].iloc[0] == 800
assert round(housing["percentage"].iloc[0], 2) == 55.17


print("Test 5 passed - Export and read back")

print("\nAll 5 tests passed!")
