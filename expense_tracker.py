"""
Personal Expense Tracker
A simple console-based application to track daily expenses.
Stores data in a CSV file so nothing is lost when you close the program.
"""

import csv
import os
from datetime import datetime

FILENAME = "expenses.csv"
HEADERS = ["Date", "Category", "Amount"]


def initialize_file():
    """Create the CSV file with headers if it doesn't already exist."""
    if not os.path.exists(FILENAME):
        with open(FILENAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


def add_expense():
    """Ask the user for expense details and save them to the CSV file."""
    category = input("Enter category (e.g. Food, Travel, Shopping): ").strip()
    amount = input("Enter amount: ").strip()

    # Basic validation so the program doesn't crash on bad input
    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount. Please enter a number.\n")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    print(f"Added: {category} - Rs.{amount} on {date}\n")


def view_expenses():
    """Print all expenses stored in the CSV file."""
    with open(FILENAME, mode="r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No expenses recorded yet.\n")
        return

    print("\n{:<12} {:<15} {:<10}".format(*rows[0]))
    print("-" * 37)
    for row in rows[1:]:
        print("{:<12} {:<15} {:<10}".format(row[0], row[1], row[2]))
    print()


def view_summary():
    """Show total spending and a category-wise breakdown."""
    totals = {}
    grand_total = 0.0

    with open(FILENAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            amount = float(row["Amount"])
            category = row["Category"]
            totals[category] = totals.get(category, 0) + amount
            grand_total += amount

    if not totals:
        print("No expenses to summarize yet.\n")
        return

    print("\nCategory-wise Spending:")
    for category, total in totals.items():
        print(f"  {category}: Rs.{total:.2f}")
    print(f"\nTotal Spending: Rs.{grand_total:.2f}\n")


def show_chart():
    """Show a pie chart of category-wise spending (requires matplotlib)."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed. Run: pip install matplotlib\n")
        return

    totals = {}
    with open(FILENAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            totals[row["Category"]] = totals.get(row["Category"], 0) + float(row["Amount"])

    if not totals:
        print("No data to chart yet.\n")
        return

    plt.figure(figsize=(6, 6))
    plt.pie(totals.values(), labels=totals.keys(), autopct="%1.1f%%")
    plt.title("Expense Breakdown by Category")
    plt.show()


def main():
    initialize_file()

    while True:
        print("===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary")
        print("4. View Chart")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_summary()
        elif choice == "4":
            show_chart()
        elif choice == "5":
            print("Goodbye! Keep tracking your expenses.")
            break
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
