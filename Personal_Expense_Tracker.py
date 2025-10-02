import csv
import os
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

# Ensure file exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Amount", "Category", "Note"])

def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (Food, Travel, Bills, etc.): ")
    note = input("Enter note: ")

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([amount, category, note])
    print("✅ Expense added successfully!")

def view_expenses():
    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

def show_summary():
    categories = {}
    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            amount = float(row["Amount"])
            category = row["Category"]
            categories[category] = categories.get(category, 0) + amount

    print("\n📊 Expense Summary:")
    for category, total in categories.items():
        print(f"{category}: ₹{total}")

    # Plot pie chart
    plt.pie(categories.values(), labels=categories.keys(), autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.show()

def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Summary (Chart)")
        print("4. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice! Try again.")

if __name__ == "__main__":
    main()
