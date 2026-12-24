
import csv
from datetime import datetime

expenses = []


# Function to add an expense
def add_expense():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please enter YYYY-MM-DD.")

    category = input("Enter category: ").strip()

    while not category:
        print("Category cannot be empty!")
        category = input("Enter category: ").strip()

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid amount.")

    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")


# Function to calculate category-wise totals
def category_totals():
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    print("\n--- CATEGORY TOTALS ---")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")


# Function to save expenses into CSV
def save_to_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved successfully to expenses.csv!")


# Main program
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Category Totals")
    print("3. Save Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        category_totals()

    elif choice == "3":
        save_to_csv()

    elif choice == "4":
        save_to_csv()
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")

