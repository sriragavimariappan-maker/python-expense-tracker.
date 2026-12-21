python-expense-tracker.
A Python script that records expenses with date, category and amount, checks the input, totals spending by category and saves everything to a CSV file.

import csv
import os
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount"]


def check_date(text):
    """Return the date as YYYY-MM-DD, or raise ValueError."""
    try:
        day = datetime.strptime(text.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Use a real date in YYYY-MM-DD form.")
    if day > date.today():
        raise ValueError("The date cannot be in the future.")
    return day.isoformat()


def check_amount(text):
    """Return the amount with 2 decimal places, or raise ValueError."""
    try:
        amount = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError("The amount must be a number, such as 250 or 99.50.")
    if not amount.is_finite() or amount <= 0:
        raise ValueError("The amount must be greater than zero.")
    if amount.as_tuple().exponent < -2:
        raise ValueError("Use at most 2 decimal places.")
    return f"{amount:.2f}"


def check_category(text):
    """Return a tidy category name, so 'food' and ' FOOD ' match."""
    category = text.strip().title()
    if not category:
        raise ValueError("The category cannot be empty.")
    return category


def load_expenses():
    """Read saved rows from the CSV file as a list of dictionaries."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expenses(expenses):
    """Write every row to the CSV file."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def totals_by_category(expenses):
    """Return a dictionary of category -> total amount."""
    totals = {}
    for row in expenses:
        category = row["category"]
        totals[category] = totals.get(category, 0) + Decimal(row["amount"])
    return totals


def ask(prompt, check):
    """Keep asking until the input passes the check."""
    while True:
        try:
            return check(input(prompt))
        except ValueError as error:
            print(error)


def main():
    expenses = load_expenses()
    while True:
        choice = input("\n1) Add expense  2) Show totals  3) Quit: ").strip()
        if choice == "1":
            expense = {
                "date": ask("Date (YYYY-MM-DD): ", check_date),
                "category": ask("Category: ", check_category),
                "amount": ask("Amount: ", check_amount),
            }
            expenses.append(expense)
            save_expenses(expenses)
            print(f"Saved to {FILE_NAME}.")
        elif choice == "2":
            if not expenses:
                print("No expenses yet.")
            for category, total in sorted(totals_by_category(expenses).items()):
                print(f"{category}: {total:.2f}")
        elif choice == "3":
            break
        else:
            print("Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
