import sqlite3
import pandas as pd

DB_NAME = "expenses.db"

def insert_expense(username, date, category, amount, payment_mode):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses (username, date, category, amount, payment_mode)
    VALUES (?, ?, ?, ?, ?)
    """, (username, date, category, amount, payment_mode))

    conn.commit()
    conn.close()

def fetch_data(username):
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql(f"SELECT * FROM expenses WHERE username='{username}'", conn)
    conn.close()
    return df