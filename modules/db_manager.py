import sqlite3
import os
from datetime import datetime

DB_PATH = "data/checks.db"

def init_db():
    """Create database and table if they don't exist."""
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        person_name TEXT NOT NULL,
        date TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_transaction(person_name: str, date: str, amount: float, description: str):
    """Insert a new transaction row."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO transactions (person_name, date, amount, description)
        VALUES (?, ?, ?, ?)
    """, (person_name, date, amount, description))
    conn.commit()
    conn.close()

def get_all_transactions():
    """Return all rows as a list of dicts."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, person_name, date, amount, description
        FROM transactions
        ORDER BY date DESC, id DESC
    """)
    rows = cur.fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row[0],
            "person_name": row[1],
            "date": row[2],
            "amount": row[3],
            "description": row[4],
        })
    return results

def get_by_person(person_name: str):
    """Return all transactions for a given person."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        SELECT id, date, amount, description
        FROM transactions
        WHERE person_name = ?
        ORDER BY date ASC, id ASC
    """, (person_name,))
    rows = cur.fetchall()
    conn.close()

    return [
        {
            "id": r[0],
            "date": r[1],
            "amount": r[2],
            "description": r[3],
        }
        for r in rows
    ]

def delete_transaction(row_id: int):
    """Delete a row by id."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DELETE FROM transactions WHERE id = ?", (row_id,))
    conn.commit()
    conn.close()
