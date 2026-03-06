from db.database import get_connection

with open("db/schema.sql") as f:
    schema = f.read()

conn = get_connection()
conn.executescript(schema)
conn.commit()
conn.close()

print("✅ Database initialized successfully")
