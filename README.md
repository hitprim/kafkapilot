# kafkapilot

Producer/Consumer паттерн на Apache Kafka + Python.
Демонстрирует асинхронную обработку документов через очередь сообщений.

## Как работает

```
Producer → Kafka (topic: documents) → Consumer
```

Producer кладёт документ в топик и сразу возвращает ответ. Consumer читает из топика и обрабатывает асинхронно. Они работают независимо.

## Стек

- Apache Kafka (KRaft mode, без Zookeeper)
- kafka-python
- Kafka UI - веб-интерфейс для мониторинга
- Docker Compose

## Запуск

```bash
# Инфраструктура
docker-compose up -d

# Consumer (в отдельном терминале)
python -m app.consumer

# Producer
python -m app.producer
```

## Мониторинг

Kafka UI: `http://localhost:8080`

Там видно топики, сообщения, consumer groups и offset каждой группы.

## Структура

```
kafkapilot/
├── app/
│   ├── producer.py   # отправляет документы в Kafka
│   └── consumer.py   # читает и обрабатывает
└── docker-compose.yml
```