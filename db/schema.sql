CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS expenses (
    expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    habit_tag TEXT,
    date TEXT NOT NULL,
    note TEXT,
    FOREIGN KEY(user_id) REFERENCES users(user_id)
);
