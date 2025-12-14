# storage/query_db.py
import sqlite3
from pathlib import Path
from pprint import pprint

DB_PATH = Path(__file__).parent / "transactions.db"

def get_all_frauds():
    """Récupère toutes les fraudes de la base de données."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM frauds")
        return [dict(row) for row in cursor.fetchall()]

if __name__ == "__main__":
    frauds = get_all_frauds()
    print(f"Nombre de fraudes détectées : {len(frauds)}")
    #pprint(frauds)
