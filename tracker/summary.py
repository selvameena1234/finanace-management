from tracker.income import get_total_income
from tracker.expenses import get_total_expense

def show_summary():
    total_income = get_total_income()
    total_expense = get_total_expense()
    balance = total_income - total_expense

    print("Total Income :", total_income)
    print("Total Expense:", total_expense)
    print("Balance      :", balance)
