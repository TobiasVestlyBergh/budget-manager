from validation import validate_transaction
from storage import load_transactions


transaction = {
    "id": "TEST1",
    "date": "2026-02-30",
    "kind": "expense",
    "category": "food",
    "amount": 20,
    "currency": "EUR"
}

try:
    validate_transaction(transaction)
except ValueError as error:
    assert "Invalid date" in str(error)
    print("Test 1 passed - Invalid calendar date")
else:
    raise AssertionError("Invalid date was accepted")


try:
    load_transactions("data/invalid_saved_transactions.json")
except ValueError as error:
    assert "Invalid saved transaction 1" in str(error)
    assert "Amount" in str(error)
    print("Test 2 passed - Invalid saved transaction")
else:
    raise AssertionError("Invalid saved data was accepted")


transactions = load_transactions("data/valid_saved_transactions.json")

assert len(transactions) == 3

print("Test 3 passed - Valid saved transactions")
print("\nAll 3 validation tests passed!")
