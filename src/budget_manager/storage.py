import json
from pathlib import Path
from validation import validate_transaction


def load_transactions(path):
    if not Path(path).exists():
        return []

    with open(path, "r", encoding="utf-8") as file:
        transactions = json.load(file)

    if not isinstance(transactions, list):
        raise ValueError("Saved data must be a list of transactions")

    seen_ids = []

    for row in range(len(transactions)):
        transaction = transactions[row]

        try:
            validate_transaction(transaction)

            if transaction["id"] in seen_ids:
                raise ValueError("Duplicate transaction ID")

            seen_ids.append(transaction["id"])

        except ValueError as error:
            raise ValueError(
                "Invalid saved transaction " +
                str(row + 1) + ": " + str(error)
            )

    return transactions


def save_transactions(transactions, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(transactions, file, indent=2)
