from models.expense import get_expenses_by_user

def calculate_total_spending(user_id):
    expenses = get_expenses_by_user(user_id)
    return sum(exp[2] for exp in expenses)
