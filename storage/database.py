# storage/database.py
import sqlite3
from pathlib import Path


# Initialisation de la connexion et du curseur
conn = sqlite3.connect('transactions.db')
cursor = conn.cursor()


DB_PATH = Path(__file__).parent / "transactions.db"

def init_db():
    """Initialise la base de données et crée les tables 'transactions' et 'frauds'."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id TEXT PRIMARY KEY,
            client_id TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            merchant TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            is_fraud BOOLEAN NOT NULL
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS frauds (
            transaction_id TEXT PRIMARY KEY,
            client_id TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,  # Ajoutez cette colonne si nécessaire
            merchant TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id)
        )
        """)
        conn.commit()
    print(f"Base de données initialisée : {DB_PATH}")

def save_transaction(transaction):
    """Sauvegarde une transaction dans la table 'transactions'."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO transactions (transaction_id, client_id, amount, currency, merchant, timestamp, is_fraud)
        VALUES (:transaction_id, :client_id, :amount, :currency, :merchant, :timestamp, :is_fraud)
        """, transaction)
        conn.commit()
    print(f"Transaction sauvegardée : {transaction['transaction_id']}")

def save_fraud(transaction):
    """Sauvegarde une fraude dans la table 'frauds'."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR IGNORE INTO frauds (transaction_id, client_id, amount, merchant, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (transaction['transaction_id'], transaction['client_id'], transaction['amount'],
              transaction['merchant'], transaction['timestamp']))
        conn.commit()
    print(f"Fraude sauvegardée : {transaction['transaction_id']}")

if __name__ == "__main__":
    init_db()
