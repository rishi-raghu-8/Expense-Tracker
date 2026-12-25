import csv
import os
from datetime import datetime
from collections import defaultdict
import calendar

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount"]

def load_expenses():
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    expenses.append({"date": row["date"], "category": row["category"],
                                     "amount": float(row["amount"])})
                except (ValueError, KeyError):
                    print("Skipping an invalid CSV row.")
    return expenses

def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)

def add_expense(expenses):
    date_text = input("Enter date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return
    category = input("Enter category: ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return
    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid amount.")
        return
    expenses.append({"date": date_text, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added and saved successfully.")

def show_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    print("\nDATE         CATEGORY           AMOUNT (₹)")
    print("-" * 45)
    for item in sorted(expenses, key=lambda x: x["date"]):
        print(f'{item["date"]:<12} {item["category"]:<18} {item["amount"]:>10.2f}')

def category_totals(expenses):
    totals = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += item["amount"]
    if not totals:
        print("No expenses to summarise.")
        return
    print("\nTOTAL SPENT BY CATEGORY")
    for category, amount in sorted(totals.items()):
        print(f"{category:<18} ₹{amount:.2f}")

def monthly_summary(expenses):
    month_text = input("Enter month (YYYY-MM): ").strip()
    try:
        month_date = datetime.strptime(month_text, "%Y-%m")
    except ValueError:
        print("Invalid month. Use YYYY-MM.")
        return
    records = [e for e in expenses if e["date"].startswith(month_text)]
    if not records:
        print("No expenses found for this month.")
        return
    total = sum(e["amount"] for e in records)
    by_category = defaultdict(float)
    for item in records:
        by_category[item["category"]] += item["amount"]
    highest = max(by_category, key=by_category.get)
    days = calendar.monthrange(month_date.year, month_date.month)[1]
    print(f"\nMONTHLY SUMMARY: {month_text}")
    print(f"Total spent: ₹{total:.2f}")
    print(f"Highest spending category: {highest} (₹{by_category[highest]:.2f})")
    print(f"Average spent per calendar day: ₹{total / days:.2f}")

def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expense record(s) from {FILE_NAME}.")
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense\n2. View all expenses\n3. Total spent per category")
        print("4. Monthly summary\n5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            category_totals(expenses)
        elif choice == "4":
            monthly_summary(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("Expenses saved. Goodbye!")
            break
        else:
            print("Invalid choice. Select 1 to 5.")

if __name__ == "__main__":
    main()
