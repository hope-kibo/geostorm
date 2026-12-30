import json
import logging
import os

import pika
import psycopg

EXCHANGE = "geostorm.events"

PENDING = """
SELECT id, type, payload FROM outbox WHERE published_at IS NULL
ORDER BY created_at LIMIT 100 FOR UPDATE SKIP LOCKED"""


class OutboxRelay:
    """Sends pending outbox events to RabbitMQ."""

    def publish_pending(self) -> None:
        credentials = pika.PlainCredentials(
            os.environ["RABBITMQ_USER"], os.environ["RABBITMQ_PASSWORD"])
        parameters = pika.ConnectionParameters(
            os.environ["RABBITMQ_HOST"], credentials=credentials)
        with pika.BlockingConnection(parameters) as broker, psycopg.connect() as db:
            channel = broker.channel()
            channel.exchange_declare(EXCHANGE, "topic", durable=True)
            channel.confirm_delivery()
            for event_id, event_type, payload in db.execute(PENDING).fetchall():
                body = json.dumps({"id": str(event_id), "type": event_type, "data": payload})
                try:
                    channel.basic_publish(
                        EXCHANGE, event_type, body,
                        pika.BasicProperties(delivery_mode=2, message_id=str(event_id)),
                        mandatory=True)
                except pika.exceptions.UnroutableError:
                    logging.warning("No consumer queue yet, %s stays pending", event_type)
                    break
                db.execute("UPDATE outbox SET published_at = now() WHERE id = %s", (event_id,))
