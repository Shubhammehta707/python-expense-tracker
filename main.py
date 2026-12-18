
import argparse
import sqlite3

from tracker import ExpenseTracker


def main():
    parser = argparse.ArgumentParser(
        description="Python Expense Tracker - SQLite Edition"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from a CSV file"
    )

    import_parser.add_argument(
        "path",
        help="Path of the CSV file"
    )

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary",
        help="Show expense summary"
    )

    summary_parser.add_argument(
        "--month",
        help="Filter by month (YYYY-MM)"
    )

    # Add command
    subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    args = parser.parse_args()

    try:
        tracker = ExpenseTracker()

        # IMPORT
        if args.command == "import":
            imported, skipped, duplicates = tracker.import_csv(args.path)

            print("\nImport completed!")
            print("New expenses:", imported)
            print("Skipped rows:", skipped)
            print("Duplicates:", duplicates)

        # SUMMARY
        elif args.command == "summary":

            if args.month:
                import re

                if not re.fullmatch(r"\d{4}-\d{2}", args.month):
                    raise ValueError(
                        "Month must be in YYYY-MM format."
                    )

            totals = tracker.totals_by_category(args.month)

            if not totals:
                print("No expenses found.")
                return

            print("\n========== EXPENSE SUMMARY ==========")

            if args.month:
                print("Month:", args.month)

            print("-" * 40)

            overall_total = 0

            for category, amount in totals.items():
                print(f"{category:<20} Rs. {amount:>10.2f}")
                overall_total += amount

            print("-" * 40)
            print(f"{'Overall Total':<20} Rs. {overall_total:>10.2f}")

        # ADD
        elif args.command == "add":

            print("\nADD NEW EXPENSE")

            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            description = input("Enter description: ")
            amount = input("Enter amount: ")

            added = tracker.add_expense(
                date, category, description, amount
            )

            if added:
                print("Expense added successfully!")
            else:
                print("This expense already exists.")

    except (FileNotFoundError, ValueError, sqlite3.Error, OSError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
