from services.insight_service import category_breakdown

def generate_monthly_report(user_id):
    breakdown = category_breakdown(user_id)

    print("\n📊 Monthly Expense Report")
    print("------------------------")
    for cat, amt in breakdown.items():
        print(f"{cat}: ₹{amt}")

    print("------------------------")
    print(f"Total: ₹{sum(breakdown.values())}")
