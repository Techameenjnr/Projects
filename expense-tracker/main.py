import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.csv"
FIELDNAMES = ["description", "amount", "category"]


def load_expenses():
    """Read saved expenses from the CSV file."""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    description = input("What was the expense for? ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    amount_text = input("Amount: ").strip()
    try:
        amount = float(amount_text)
    except ValueError:
        print("Please enter a valid number.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    category = input("Category (e.g. food, transport, school): ").strip()
    if not category:
        category = "Uncategorised"

    expenses.append({
        "description": description,
        "amount": f"{amount:.2f}",
        "category": category.title(),
    })
    save_expenses(expenses)
    print("Expense saved.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- Your Expenses ---")
    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. {expense['description']} | "
            f"{expense['category']} | ₦{float(expense['amount']):,.2f}"
        )


def show_total(expenses):
    total = sum(float(expense["amount"]) for expense in expenses)
    print(f"Total expenses: ₦{total:,.2f}")


def show_category_summary(expenses):
    if not expenses:
        print("No expenses to summarise.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])
        totals[category] = totals.get(category, 0) + amount

    print("\n--- Spending by Category ---")
    for category, amount in sorted(totals.items()):
        print(f"{category}: ₦{amount:,.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Category summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            show_category_summary(expenses)
        elif choice == "5":
            print("Your expenses are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
