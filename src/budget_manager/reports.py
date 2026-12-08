from pathlib import Path
import argparse
from analysis import validate_file, prepare_data, filter_data
from analysis import overview, monthly_summary, category_ranking

parser = argparse.ArgumentParser()

parser.add_argument("command", choices=["analyze", "export"])
parser.add_argument("file")
parser.add_argument("--month")
parser.add_argument("--category")

args = parser.parse_args()

try:
    data = validate_file(args.file)
except ValueError as error:
    print(error)
    data = []

if len(data) == 0:
    print("No valid transactions to analyze")
else:
    data = prepare_data(data)
    data = filter_data(data, args.month, args.category)

    if len(data) == 0:
        print("No matching transactions")
    else:
        print("Overview:")
        print(overview(data))

        print("\nMonthly summary:")
        monthly = monthly_summary(data)
        print(monthly)

        print("\nCategory ranking:")
        ranking = category_ranking(data)
        print(ranking)

        expenses = data.loc[data["kind"] == "expense"]
       
        for currency in ["EUR", "USD"]:
            currency_data = data.loc[data["currency"] == currency]
            currency_expenses = expenses.loc[expenses["currency"] == currency]
            
            if len(currency_data) > 0 and len(currency_expenses) == 0:
                print(currency, "- Category percentage: N/A (no expenses)")

        if args.command == "export":
            if Path("reports/monthly_summary.csv").exists() or Path("reports/category_ranking.csv").exists():
                print("Export cancelled: report files already exist")
            else:
                monthly.to_csv("reports/monthly_summary.csv", index=False)
                ranking.to_csv("reports/category_ranking.csv", index=False)
                print("\nReports exported successfully")