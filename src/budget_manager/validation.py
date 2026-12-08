from datetime import datetime
import math


def validate_transaction(transaction):
    if not isinstance(transaction, dict):
        raise ValueError("Invalid transaction record")

    for field in ["id", "date", "kind", "category", "amount", "currency"]:
        if field not in transaction:
            raise ValueError("Missing field: " + field)

    if not isinstance(transaction["id"], str) or not transaction["id"].strip():
        raise ValueError("Invalid transaction ID")

    amount = transaction["amount"]

    if (isinstance(amount, bool) or
            not isinstance(amount, (int, float)) or
            not math.isfinite(amount) or amount <= 0):
        raise ValueError("Amount must be a positive finite number")

    if transaction["kind"] not in ["income", "expense"]:
        raise ValueError("Invalid transaction kind")

    if transaction["category"] not in ["food", "transport", "housing", "salary", "other"]:
        raise ValueError("Invalid category")

    if transaction["currency"] != "EUR":
        raise ValueError("Invalid currency")

    date = transaction["date"]

    if (not isinstance(date, str) or len(date) != 10 or
            date[4] != "-" or date[7] != "-" or
            not date.replace("-", "").isdigit()):
        raise ValueError("Invalid date")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date")

    return transaction
