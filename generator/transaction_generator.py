
import sys
from pathlib import Path

# Ajoute le chemin racine du projet aux chemins de recherche de Python
project_root = str(Path(__file__).parent.parent)
if project_root not in sys.path:
    sys.path.append(project_root)

# generator/transaction_generator.py
from storage.database import save_transaction 
import random
import time
import json
from datetime import datetime
from confluent_kafka import Producer

def generate_transaction():
    """Génère une fausse transaction bancaire."""
    return {
        "transaction_id": f"txn_{int(datetime.now().timestamp())}",
        "client_id": random.choice(["client_1", "client_2", "client_3", "client_4", "client_5"]),
        "amount": round(random.uniform(10, 1000), 2),
        "currency": "EUR",
        "merchant": random.choice(["Amazon", "Carrefour", "Netflix", "Uber", "Lidl"]),
        "timestamp": datetime.now().isoformat(),
        "is_fraud": random.choices([True, False], weights=[0.05, 0.95])[0]
    }

def send_transaction(transaction):
    producer = Producer({"bootstrap.servers": "localhost:9092"})
    producer.produce("transactions", value=json.dumps(transaction).encode("utf-8"))
    producer.flush()
    print(f"Transaction envoyée à Kafka : {transaction}")
    save_transaction(transaction)  # Sauvegarde dans la base de données

if __name__ == "__main__":
    print("Générateur de transactions bancaires en temps réel. Appuie sur Ctrl+C pour arrêter.")
    try:
        while True:
            transaction = generate_transaction()
            send_transaction(transaction)
            time.sleep(1)  # Une transaction par seconde
    except KeyboardInterrupt:
        print("\nArrêt du générateur.")
