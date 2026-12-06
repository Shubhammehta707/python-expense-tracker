
import csv



import csv

def load_expenses(path):
    expenses = []

    try:
        with open(path, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    except FileNotFoundError:
        print("CSV file not found!")

    except (ValueError, KeyError, TypeError) as error:
        print("Invalid CSV data:", error)

    return expenses



# 2. Calculate total spending
def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 3. Calculate category-wise totals
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        cat = expense["category"]
        amount = expense["amount"]

        totals[cat] = totals.get(cat, 0) + amount

    return totals


# 4. Find the biggest expense
def biggest_expense(expenses):
    if not expenses:
        return None

    biggest = expenses[0]

    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense

    return biggest


# 5. Display all expenses
def show_all(expenses):
    if not expenses:
        print("No expenses available.")
        return

    print("\n" + "=" * 65)
    print(f"{'DATE':<14}{'CATEGORY':<16}{'DESCRIPTION':<22}{'AMOUNT':>10}")
    print("=" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<14}"
            f"{expense['category']:<16}"
            f"{expense['description']:<22}"
            f"{expense['amount']:>10.2f}"
        )

    print("=" * 65)


# 6. Main menu
def main():
    expenses = load_expenses("data/expenses.csv")

    if not expenses:
        print("No expense records loaded.")
        return

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Show all expenses")
        print("2. Show total spending")
        print("3. Totals by category")
        print("4. Biggest expense")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_all(expenses)

        elif choice == "2":
            print(f"\nTotal Spent: Rs. {total_spent(expenses):.2f}")

        elif choice == "3":
            print("\nCATEGORY WISE EXPENSES")
            print("-" * 30)

            for category, amount in totals_by_category(expenses).items():
                print(f"{category:<18} Rs. {amount:>8.2f}")

            print("-" * 30)

        elif choice == "4":
            biggest = biggest_expense(expenses)

            print("\nBIGGEST EXPENSE")
            print(f"Date: {biggest['date']}")
            print(f"Category: {biggest['category']}")
            print(f"Description: {biggest['description']}")
            print(f"Amount: Rs. {biggest['amount']:.2f}")

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
