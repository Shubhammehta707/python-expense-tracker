
from tracker import ExpenseTracker


CSV_PATH = "data/expenses.csv"
REPORT_PATH = "reports/report.json"


def show_all(tracker):
    if not tracker.expenses:
        print("No expenses available.")
        return

    print("\n" + "=" * 70)
    print(f"{'DATE':<14}{'CATEGORY':<16}{'DESCRIPTION':<22}AMOUNT")
    print("=" * 70)

    for expense in tracker.expenses:
        print(expense)

    print("=" * 70)


def add_new_expense(tracker):
    print("\nADD NEW EXPENSE")

    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    description = input("Enter description: ")
    amount = input("Enter amount: ")

    try:
        tracker.add_expense(date, category, description, amount)
        print("Expense added successfully!")

    except (ValueError, OSError) as error:
        print("Could not add expense:", error)


def show_categories(tracker):
    print("\nCATEGORY TOTALS")
    print("-" * 35)

    for category, amount in tracker.totals_by_category().items():
        print(f"{category:<18} Rs. {amount:>10.2f}")

    print("-" * 35)
    print(f"{'Overall Total':<18} Rs. {tracker.total_spent():>10.2f}")


def search_expenses(tracker):
    keyword = input("Enter description keyword: ")

    results = tracker.search_expenses(keyword)

    if results:
        print("\nSEARCH RESULTS")

        for expense in results:
            print(expense)
    else:
        print("No matching expenses found.")


def main():
    tracker = ExpenseTracker(CSV_PATH)

    print("Loaded:", len(tracker.expenses), "expenses")
    print("Skipped:", tracker.skipped, "invalid rows")

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Show all expenses")
        print("2. Show total spending")
        print("3. Totals by category")
        print("4. Biggest expense")
        print("5. Add expense")
        print("6. Search expenses")
        print("7. Export JSON report")
        print("8. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_all(tracker)

        elif choice == "2":
            print(f"Total: Rs. {tracker.total_spent():.2f}")

        elif choice == "3":
            show_categories(tracker)

        elif choice == "4":
            biggest = tracker.biggest_expense()

            if biggest:
                print("\nBiggest expense:")
                print(biggest)
            else:
                print("No expenses available.")

        elif choice == "5":
            add_new_expense(tracker)

        elif choice == "6":
            search_expenses(tracker)

        elif choice == "7":
            try:
                tracker.export_report(REPORT_PATH)
            except OSError as error:
                print("Export failed:", error)

        elif choice == "8":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Select 1-8.")


if __name__ == "__main__":
    main()
