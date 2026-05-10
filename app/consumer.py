import json
from kafka import KafkaConsumer


consumer = KafkaConsumer(
    "documents",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    group_id="document-processors",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
)


def process_document(document: dict) -> None:
    print(f"Обрабатываем: {document['filename']}")
    print(f"Контент: {document['content'][:100]}")
    # Здесь был бы вызов RAG pipeline


if __name__ == "__main__":
    print("Consumer запущен, ждём сообщений...")
    for message in consumer:
        print(f"Получено сообщение из партиции {message.partition}")
        process_document(message.value)