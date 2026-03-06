from db.database import get_connection

def add_expense(user_id, amount, category, habit_tag, date, note):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses 
        (user_id, amount, category, habit_tag, date, note)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, amount, category, habit_tag, date, note))
    conn.commit()
    conn.close()

def get_expenses_by_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM expenses WHERE user_id = ?",
        (user_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
