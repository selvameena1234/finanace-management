expense_list = []

def add_expense(amount):
    expense_list.append(amount)

def get_total_expense():
    return sum(expense_list)
