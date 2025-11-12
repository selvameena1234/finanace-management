from tracker import income, expenses, summary

def main():
    while True:
        print("\n=== Personal Finance Tracker ===")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amt = float(input("Enter income amount: "))
            src = input("Enter income source: ")
            income.add_income(amt, src)

        elif choice == "2":
            amt = float(input("Enter expense amount: "))
            cat = input("Enter expense category: ")
            expenses.add_expense(amt, cat)

        elif choice == "3":
            summary.show_summary()

        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice!")

from tracker import income, expenses, summary

def main():
    while True:
        print("\n=== Personal Finance Tracker ===")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amt = float(input("Enter income amount: "))
            src = input("Enter income source: ")
            income.add_income(amt, src)

        elif choice == "2":
            amt = float(input("Enter expense amount: "))
            cat = input("Enter expense category: ")
            expenses.add_expense(amt, cat)

        elif choice == "3":
            summary.show_summary()

        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
