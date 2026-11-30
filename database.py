import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("expenses.db")

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('Income', 'Expense')),
                amount REAL NOT NULL CHECK(amount > 0),
                category TEXT NOT NULL,
                tx_date TEXT NOT NULL
            )
        """)

def add_transaction(title, kind, amount, category, tx_date):
    with connect() as conn:
        conn.execute(
            "INSERT INTO transactions (title, kind, amount, category, tx_date) VALUES (?, ?, ?, ?, ?)",
            (title, kind, amount, category, tx_date)
        )

def get_transactions():
    with connect() as conn:
        return conn.execute("SELECT * FROM transactions ORDER BY tx_date DESC, id DESC").fetchall()

def get_summary():
    with connect() as conn:
        income = conn.execute("SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE kind='Income'").fetchone()[0]
        expense = conn.execute("SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE kind='Expense'").fetchone()[0]
        return {"income": income, "expense": expense, "balance": income - expense}

def delete_transaction(transaction_id):
    with connect() as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
