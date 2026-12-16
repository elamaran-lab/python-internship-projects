import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
FIELDNAMES = ["date", "category", "description", "amount"]


def init_csv():
    """Create the CSV file with headers if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    """Read all expenses from the CSV file."""
    init_csv()
    expenses = []
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                row["amount"] = float(row["amount"])
                expenses.append(row)
            except (ValueError, KeyError):
                continue
    return expenses


def add_expense():
    """Prompt user for expense details and append to CSV."""
    date_input = input("Enter date (YYYY-MM-DD) [Leave blank for today]: ").strip()
    if not date_input:
        date_str = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            date_str = date_input
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.")
            return

    category = input("Enter category (e.g., Food, Travel, Bills, Shopping): ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip() or "No description"

    try:
        amount = float(input("Enter amount: ").strip())
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid amount! Please enter a numeric value.")
        return

    init_csv()
    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow({
            "date": date_str,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}"
        })

    print(f"Saved: [{date_str}] {category} - {description} : Rs.{amount:.2f}")


def print_expenses(expenses):
    """Display formatted expense records."""
    if not expenses:
        print("No expenses found.")
        return

    print("\n" + "-" * 65)
    print(f"{'Date':<12} | {'Category':<15} | {'Description':<22} | {'Amount':>8}")
    print("-" * 65)
    for item in expenses:
        print(
            f"{item['date']:<12} | {item['category']:<15} | "
            f"{item['description'][:22]:<22} | {item['amount']:>8.2f}"
        )
    print("-" * 65)


def view_expenses():
    """View all saved expenses."""
    expenses = load_expenses()
    print_expenses(expenses)


def filter_expenses():
    """Filter expenses by category or date."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nFilter by:")
    print("1. Category")
    print("2. Date (YYYY-MM-DD)")
    choice = input("Select filter option (1-2): ").strip()

    if choice == "1":
        cat = input("Enter category to filter: ").strip().lower()
        filtered = [e for e in expenses if e["category"].lower() == cat]
        print_expenses(filtered)
    elif choice == "2":
        date_val = input("Enter date (YYYY-MM-DD): ").strip()
        filtered = [e for e in expenses if e["date"] == date_val]
        print_expenses(filtered)
    else:
        print("Invalid filter choice.")


def category_summary():
    """Calculate and display total, count, and average per category."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses available for summary.")
        return

    summary = {}
    grand_total = 0.0

    for item in expenses:
        cat = item["category"]
        amt = item["amount"]
        grand_total += amt
        if cat not in summary:
            summary[cat] = {"total": 0.0, "count": 0}
        summary[cat]["total"] += amt
        summary[cat]["count"] += 1

    print("\n=== Category Summary Statistics ===")
    print(f"{'Category':<18} | {'Count':>5} | {'Total':>10} | {'Average':>10} | {'Share':>6}")
    print("-" * 62)
    for cat, data in sorted(summary.items(), key=lambda x: x[1]["total"], reverse=True):
        avg = data["total"] / data["count"]
        share = (data["total"] / grand_total) * 100
        print(
            f"{cat:<18} | {data['count']:>5} | {data['total']:>10.2f} | "
            f"{avg:>10.2f} | {share:>5.1f}%"
        )
    print("-" * 62)
    print(f"Total Expenses: {len(expenses)} | Grand Total: Rs.{grand_total:.2f}")


def main():
    while True:
        print("\n=== Project 03: Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses (by Category / Date)")
        print("4. Category Summary Statistics")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
