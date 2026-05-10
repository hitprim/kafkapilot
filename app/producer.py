import json
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)


def send_document(topic: str, document: dict) -> None:
    producer.send(topic, value=document)
    producer.flush()
    print(f"Отправлено в топик {topic}: {document}")


if __name__ == "__main__":
    send_document(
        topic="documents",
        document={
            "filename": "test.txt",
            "content": "Это тестовый документ для обработки через Kafka.",
        },
    )