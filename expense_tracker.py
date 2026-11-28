
import json
import os
from datetime import datetime

file = "expenses.json"

def load_data():
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

def add_expense(data):
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    note = input("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    data.append(expense)
    save_data(data)
    print("Expense added successfully!")

def show_expenses(data):
    for item in data:
        print(item)

def show_total(data):
    total = 0

    for item in data:
        total = total + item["amount"]

    print("Total expenses = ₹", total)

def main():
    data = load_data()

    while True:
        print("\n1. Add Expense")
        print("2. Show Expenses")
        print("3. Show Total")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(data)

        elif choice == "2":
            show_expenses(data)

        elif choice == "3":
            show_total(data)

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

main()
