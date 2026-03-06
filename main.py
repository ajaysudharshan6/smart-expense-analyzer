from models.user import create_user, get_user_by_email
from models.expense import add_expense
from reports.report_generator import generate_monthly_report
from datetime import date

def main():
    print("💰 Smart Expense & Habit Analyzer")

    email = input("Enter email: ")
    user = get_user_by_email(email)

    if not user:
        name = input("Enter name: ")
        create_user(name, email)
        user = get_user_by_email(email)

    user_id = user[0]

    while True:
        print("\n1. Add Expense")
        print("2. View Monthly Report")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            habit = input("Habit Tag (Stress/Boredom/etc): ")
            note = input("Note: ")

            add_expense(
                user_id, amount, category,
                habit, date.today().isoformat(), note
            )

        elif choice == "2":
            generate_monthly_report(user_id)

        elif choice == "3":
            break

if __name__ == "__main__":
    main()
