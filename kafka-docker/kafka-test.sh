docker-compose up -d
# Starting zookeeper ... done
# Starting kafka     ... done
# cette commande sert à démarrer les conteneurs Docker pour Kafka et Zookeeper en arrière-plan.
# il faut qu'un .yml soit présent dans le même répertoire que ce script
# le fichier yml doit contenir la configuration des services kafka et zookeeper
# Vérification que les conteneurs sont en cours d'exécution
docker-compose ps
#      Name                    Command               State           Ports
# ------------------------------------------------------------------------
# kafka-docker_kafka_1     /etc/confluent/docker/run   Up

docker-compose exec kafka kafka-topics --create --topic transactions --bootstrap-server localhost:9092
# Created topic transactions.

docker-compose exec kafka kafka-topics --list --bootstrap-server localhost:9092
# transactions

# new terminal
docker-compose exec kafka kafka-console-producer --topic transactions --bootstrap-server localhost:9092
# >{"id": 1, "amount": 100.0, "type": "deposit"}
# >{"id": 2, "amount": 50.0, "type": "withdrawal"}
# >{"id": 3, "amount": 200.0, "type": "deposit"}

# new terminal
docker-compose exec kafka kafka-console-consumer --topic transactions --from-beginning --bootstrap-server localhost:9092
# {"id": 1, "amount": 100.0, "type": "deposit"}
# {"id": 2, "amount": 50.0, "type": "withdrawal"}
# {"id": 3, "amount": 200.0, "type": "deposit"}

# Kafka Docker setup complete
# You can now produce and consume messages to/from the 'transactions' topic.
# To stop the Kafka and Zookeeper containers, run:
# docker-compose down
# To remove all data, run:
# docker-compose down -v
# End of kafka-test.sh

# Kafka est utilisé ici pour simuler un flux de données en temps réel de transactions bancaires.
# Cela permet de tester et de développer des applications de traitement de flux de données.
# Vous pouvez étendre ce script pour inclure des producteurs et consommateurs plus complexes selon vos besoins.

# Kafka est une plateforme de streaming distribuée qui permet de publier, souscrire, stocker et traiter des flux de données en temps réel.
# il est tres utile dans les cas ou vous avez besoin de traiter de grandes quantités de données en temps réel, comme dans les applications de surveillance, d'analyse en temps réel, de traitement de logs, etc.

# Outre Kafka, d'autres technologies de streaming de données incluent Apache Flink, Apache Storm, et Amazon Kinesis.

# la plus utilisé à ce jour est Apache Kafka, en raison de sa robustesse, de sa scalabilité et de son écosystème riche.