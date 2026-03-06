from models.expense import get_expenses_by_user

def category_breakdown(user_id):
    expenses = get_expenses_by_user(user_id)
    breakdown = {}

    for exp in expenses:
        category = exp[3]
        amount = exp[2]
        breakdown[category] = breakdown.get(category, 0) + amount

    return breakdown

def detect_food_overspending(user_id):
    breakdown = category_breakdown(user_id)
    total = sum(breakdown.values())

    food = breakdown.get("Food", 0)
    if total > 0 and food / total > 0.3:
        return "⚠ High food spending detected!"
    return "Food spending is under control."
