"""
FILE: backend/app/queue/rabbitmq_client.py
PURPOSE: Async RabbitMQ client for publishing and consuming messages.

PRD SECTION REFERENCE: Section 4.2 - Technology Stack (RabbitMQ); Section 11.1 - Ingestion Pipeline

WHAT TO BUILD:
- Implement RabbitMQClient using aio-pika for full async support (replace pika BlockingConnection).
- Methods:
  1. connect(): create async connection and channel.
  2. close(): close connection and channel.
  3. declare_queue(queue_name, durable=True): declare a durable queue.
  4. publish(queue_name, message): publish a JSON message.
  5. consume(queue_name, callback): start consuming with async callback.

KEY REQUIREMENTS:
- Must use aio-pika (fully async) instead of pika BlockingConnection.
- Connection and channel should be lazy-created.
- Messages must be JSON-serialized with UTF-8 encoding.
- publish must support persistent delivery (delivery_mode=2).
- consume callback must be async and receive (message) object.
- Handle connection failures with retry (exponential backoff).

DATA MODELS / SCHEMAS USED:
- Message payload: JSON dict with keys job_type, tenant_id, payload, created_at.

DEPENDENCIES (already in file):
- aio-pika (recommended replacement for pika in async code)
- app.config.settings

ACCEPTANCE CRITERIA:
- [ ] connect creates async connection and channel.
- [ ] publish sends persistent JSON messages.
- [ ] consume starts an async consumer with callback.
- [ ] declare_queue creates durable queues.
- [ ] close cleanly shuts down connection and channel.
- [ ] Handles connection errors with retry logic.

TODO: Replace all stub code below with full working implementation.
"""

"""RabbitMQ async client wrapper."""

from typing import Any, Callable, Optional

import pika
from pika.adapters.asyncio_connection import AsyncioConnection

from app.config import settings


class RabbitMQClient:
    """Async RabbitMQ publisher and consumer.

    TODO: Use aio-pika for full async support.
    """

    def __init__(self) -> None:
        """Initialize RabbitMQ client."""
        self._connection: Optional[Any] = None
        self._channel: Optional[Any] = None

    async def connect(self) -> None:
        """Create async RabbitMQ connection."""
        parameters = pika.URLParameters(settings.RABBITMQ_URL)
        self._connection = pika.BlockingConnection(parameters)
        self._channel = self._connection.channel()

    async def close(self) -> None:
        """Close RabbitMQ connection."""
        if self._connection and not self._connection.is_closed:
            self._connection.close()

    async def declare_queue(self, queue_name: str, durable: bool = True) -> None:
        """Declare a queue.

        Args:
            queue_name: Queue name.
            durable: Durable flag.
        """
        if not self._channel:
            await self.connect()
        self._channel.queue_declare(queue=queue_name, durable=durable)

    async def publish(self, queue_name: str, message: str) -> None:
        """Publish a message to a queue.

        Args:
            queue_name: Target queue.
            message: Message body.
        """
        if not self._channel:
            await self.connect()
        self._channel.basic_publish(
            exchange="",
            routing_key=queue_name,
            body=message.encode("utf-8"),
        )

    async def consume(
        self, queue_name: str, callback: Callable[[Any, Any, Any, bytes], None]
    ) -> None:
        """Start consuming messages from a queue.

        Args:
            queue_name: Source queue.
            callback: Message callback function.
        """
        if not self._channel:
            await self.connect()
        self._channel.basic_consume(queue=queue_name, on_message_callback=callback)
        self._channel.start_consuming()


rabbitmq_client = RabbitMQClient()
