import sys
from pathlib import Path

# Ajoute le chemin racine du projet aux chemins de recherche de Python
project_root = str(Path(__file__).parent.parent)
if project_root not in sys.path:
    sys.path.append(project_root)

# Importez uniquement save_fraud depuis database.py
from storage.database import save_fraud
from confluent_kafka import Consumer
import json

def detect_fraud(transaction):
    if transaction["amount"] > 500:
        print(f"⚠️ Fraude détectée : {transaction}")
        save_fraud(transaction)  # Utilise la fonction importée
    else:
        print(f"Transaction normale : {transaction}")

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "fraud-detector",
    "auto.offset.reset": "earliest"
})
consumer.subscribe(["transactions"])

try:
    print("Détecteur de fraude en cours... (Ctrl+C pour arrêter)")
    while True:
        msg = consumer.poll(1.0)
        if msg is not None:
            transaction = json.loads(msg.value().decode("utf-8"))
            detect_fraud(transaction)
except KeyboardInterrupt:
    print("\nArrêt du détecteur de fraude.")
