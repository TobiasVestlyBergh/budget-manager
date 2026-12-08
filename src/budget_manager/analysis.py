import pandas as pd


def validate_file(path):
    required = ["id", "date", "kind", "category", "amount", "currency"]

    try:
        data = pd.read_csv(path, sep=",", encoding="utf-8")
    except FileNotFoundError:
        print("File not found:", path)
        return pd.DataFrame(columns=required)
    except pd.errors.EmptyDataError:
        print("Empty dataset:", path)
        return pd.DataFrame(columns=required)

    for column in required:
        if column not in data.columns:
            raise ValueError("Missing column: " + column)

    if len(data) == 0:
        print("The dataset is empty")
        return data

    seen_ids = []
    valid_rows = []

    for row in range(len(data)):
        errors = []

        transaction_id = data.loc[row, "id"]
        date = data.loc[row, "date"]
        kind = data.loc[row, "kind"]
        category = data.loc[row, "category"]
        amount = data.loc[row, "amount"]
        currency = data.loc[row, "currency"]

        if pd.isna(transaction_id) or str(transaction_id).strip() == "":
            errors.append("Missing ID")
        elif transaction_id in seen_ids:
            errors.append("Duplicate ID")

        if pd.isna(date):
            errors.append("Invalid date")
        else:
            try:
                pd.to_datetime(date, format="%Y-%m-%d")
            except (ValueError, TypeError):
                errors.append("Invalid date")

        if kind not in ["income", "expense"]:
            errors.append("Invalid kind")

        if category not in ["food", "transport", "housing", "salary", "other"]:
            errors.append("Invalid category")

        if currency not in ["EUR", "USD"]:
            errors.append("Invalid currency")

        try:
            number = float(amount)
            if pd.isna(number) or number <= 0 or number in [float("inf"), float("-inf")]:
                errors.append("Invalid amount")
        except (ValueError, TypeError):
            errors.append("Invalid amount")

        if errors:
            print("CSV line", row + 2, "-", ", ".join(errors))
        else:
            seen_ids.append(transaction_id)
            valid_rows.append(row)

    valid = data.loc[valid_rows].copy()
    valid["amount"] = valid["amount"].astype(float)
    return valid


def prepare_data(data):
    data = data.copy()

    data["month"] = pd.to_datetime(
        data["date"], format="%Y-%m-%d"
    ).dt.to_period("M").astype(str)

    data["income"] = 0.0
    data["expenses"] = 0.0

    data.loc[data["kind"] == "income", "income"] = data["amount"]
    data.loc[data["kind"] == "expense", "expenses"] = data["amount"]

    return data


def filter_data(data, month=None, category=None):
    if month:
        data = data.loc[data["month"] == month]

    if category:
        data = data.loc[data["category"] == category]

    return data


def overview(data):
    result = data.groupby("currency", as_index=False).agg(
        transactions=("id", "size"),
        income=("income", "sum"),
        expenses=("expenses", "sum")
    )

    result["balance"] = result["income"] - result["expenses"]
    return result


def monthly_summary(data):
    result = data.groupby(["month", "currency"], as_index=False).agg(
        income=("income", "sum"),
        expenses=("expenses", "sum")
    )

    result["balance"] = result["income"] - result["expenses"]
    return result


def category_ranking(data):
    expense_data = data.loc[data["kind"] == "expense"]

    result = expense_data.groupby(
        ["currency", "category"], as_index=False
    ).agg(expenses=("amount", "sum"))

    result["percentage"] = 0.0

    for row in range(len(result)):
        currency = result.loc[row, "currency"]

        total = expense_data.loc[
            expense_data["currency"] == currency, "amount"
        ].sum()

        if total > 0:
            result.loc[row, "percentage"] = (
                100 * result.loc[row, "expenses"] / total
            )

    return result.sort_values(
        ["currency", "expenses"], ascending=[True, False]
    )


if __name__ == "__main__":
    data = validate_file("data/sample_transactions.csv")
    data = prepare_data(data)

    print("\nOverview:")
    print(overview(data))

    print("\nMonthly summary:")
    print(monthly_summary(data))

    print("\nCategory ranking:")
    print(category_ranking(data))

    print("\nChecking invalid sample:")
    valid = validate_file("data/invalid_transactions.csv")
    print("Valid transactions:", len(valid))
