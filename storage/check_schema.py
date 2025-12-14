# storage/check_schema.py
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "transactions.db"

def show_schema():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table';")
        schemas = cursor.fetchall()
        for schema in schemas:
            print(f"Schema:\n{schema[0]}\n")

if __name__ == "__main__":
    show_schema()
