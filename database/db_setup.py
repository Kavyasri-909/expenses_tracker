import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "expenses.db")

def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        date TEXT,
        category TEXT,
        amount REAL,
        payment_mode TEXT
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()