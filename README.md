
# 💰 Python Expense Tracker

## 📌 Project Overview

The Python Expense Tracker is a simple command-line application developed using Python. It helps users record, organize, and manage their daily expenses.

The application allows users to enter expenses with a date, category, and amount. It stores expense records using Python dictionaries, calculates category-wise spending totals, validates user inputs, and exports all recorded expenses into a CSV file.

The generated CSV file can be opened using Microsoft Excel, Google Sheets, or any other spreadsheet application.

This project demonstrates the practical implementation of Python programming concepts, including dictionaries, lists, functions, loops, conditional statements, exception handling, date validation, and file handling.

---

## 🎯 Project Objectives

- Develop a simple expense management application.
- Record expenses with date, category, and amount.
- Store expense information using dictionaries.
- Calculate total spending for each category.
- Validate dates and expense amounts before saving.
- Generate a CSV file to store expense records.
- Practice Python data structures and file handling.

---

## ✨ Features

### 1. Add Expenses
Users can enter:
- Expense date (YYYY-MM-DD)
- Expense category
- Expense amount

Each expense is stored as a dictionary containing the three fields.

### 2. Input Validation
The application checks user inputs before recording expenses.

- Accepts only valid dates.
- Rejects invalid date formats.
- Rejects zero and negative amounts.
- Rejects non-numeric amounts.
- Prevents empty category names.

### 3. Category-wise Expense Summary
The application calculates the total amount spent in each category.

Example categories:
- Food
- Travel
- Shopping
- Education
- Entertainment

### 4. CSV File Generation
All recorded expenses can be exported into a CSV file named `expenses.csv`.

The CSV file contains:
- Date
- Category
- Amount

The generated file can be opened in spreadsheet applications for further analysis.

### 5. Menu-driven Interface
The application provides four options:

1. Add Expense
2. View Category Totals
3. Save Expenses to CSV
4. Exit

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CSV Module | Writing expense records into CSV files |
| Datetime Module | Validating expense dates |
| Decimal Module | Validating and calculating monetary amounts |
| Dictionaries | Storing individual expense records |
| Lists | Managing multiple expense records |

---

## 📂 Project Structure

```text
Python-Expense-Tracker/
│
├── expense_tracker.py
│
├── expenses.csv
│
└── README.md
```

---

## ⚙️ Requirements

- Python 3.x
- Visual Studio Code (recommended)
- Basic knowledge of Python
- No external Python libraries required.

---

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Python-Expense-Tracker
```

### Step 3: Run the Python Program

```bash
python expense_tracker.py
```

### Step 4: Select an Option

Follow the instructions displayed in the terminal to add expenses, view totals, or export records.

---

## 💻 Sample Program Output

```text
===== EXPENSE TRACKER =====

1. Add Expense
2. View Category Totals
3. Save Expenses to CSV
4. Exit

Enter your choice: 1

Enter date (YYYY-MM-DD): 2026-12-24
Enter category: Food
Enter amount: 150

Expense added successfully!
```

### Category-wise Summary

```text
--- Category-wise Spending ---

Food: Rs. 350
Travel: Rs. 100
Shopping: Rs. 500
```

### CSV Output

The generated `expenses.csv` file will contain:

| date | category | amount |
|---|---|---:|
| 2026-12-24 | Food | 150 |
| 2026-12-24 | Travel | 100 |
| 2026-12-24 | Food | 200 |
| 2026-12-24 | Shopping | 500 |

---

## 🧠 Python Concepts Implemented

This project demonstrates the following Python concepts:

- Variables and data types
- Lists and dictionaries
- User-defined functions
- Conditional statements
- While loops and for loops
- Exception handling
- Date validation
- Data validation
- Dictionary-based CSV writing
- File handling using the CSV module
- Decimal arithmetic

---

## 📈 Expected Outcome

The final application successfully records daily expenses, validates the entered information, calculates category-wise spending totals, and generates a CSV file containing the expense records.

This provides a simple and organized way to manage expense information using Python.

---

## 🔮 Future Enhancements

The application can be improved further by adding:

- Monthly expense reports.
- Total overall spending calculation.
- Search and filter options.
- Expense editing and deletion.
- Automatic loading of previously saved expenses.
- Graphical user interface.
- Data visualization using charts.

---
### Project Information
- Project Name: Python Expense Tracker
- Task: Task 02
- Level: Level 2 – Python Programming
- Project Type: Individual Programming Task

---

## 📜 Conclusion

The Python Expense Tracker project provides practical experience in developing a menu-driven Python application.

By implementing dictionaries, data validation, category-wise calculations, and CSV file handling, this project demonstrates the use of fundamental Python programming concepts in solving a real-world problem.

The project is designed to be simple, understandable, and easy to extend with additional features.

