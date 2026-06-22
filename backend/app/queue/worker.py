"""
FILE: backend/app/queue/worker.py
PURPOSE: Background worker entrypoint that consumes RabbitMQ messages and processes jobs.

PRD SECTION REFERENCE: Section 4.2 - Technology Stack (RabbitMQ); Section 11.1 - Ingestion Pipeline

WHAT TO BUILD:
- Implement JobWorker class that:
  1. Connects to RabbitMQ and declares the extraction_jobs queue.
  2. Consumes messages and dispatches based on job_type:
     - "document_parse": triggers ExtractionPipeline preprocessing + OCR + layout + chunking.
     - "extraction_run": triggers LangGraph agent pipeline for schema extraction.
  3. Updates job status and progress in MySQL and Redis.
  4. ack() on success; nack(requeue=False) on failure after logging.
- Implement main() entrypoint for CLI execution.

KEY REQUIREMENTS:
- Worker must be fully async (use aio-pika consumer).
- Job processing must enforce tenant isolation.
- Errors must be logged and stored in job.error_log.
- Progress updates should be published to Redis pub/sub (channel: tenant:{tenant_id}:job:{job_id}:progress).
- Messages must be JSON-decoded safely.
- Worker should handle shutdown signals gracefully (SIGINT/SIGTERM).

DATA MODELS / SCHEMAS USED:
- Message schema: {job_type, tenant_id, payload: {job_id, document_ids, schema_id, configuration}, created_at}
- Job model (PRD 7.3): id, tenant_id, status, progress, error_log.

DEPENDENCIES (already in file):
- app.config.settings
- app.queue.rabbitmq_client.RabbitMQClient (to be replaced with aio-pika consumer)
- app.extraction.pipeline.ExtractionPipeline (expected)
- app.agents.graph.build_langgraph (expected)

ACCEPTANCE CRITERIA:
- [ ] Worker starts and consumes messages from extraction_jobs queue.
- [ ] document_parse jobs trigger the full ingestion pipeline.
- [ ] extraction_run jobs trigger the LangGraph extraction pipeline.
- [ ] Job status and progress are updated in DB and Redis.
- [ ] Failed jobs are nacked without requeue and error is logged.
- [ ] Graceful shutdown on SIGINT/SIGTERM.

TODO: Replace all stub code below with full working implementation.
"""

"""Background worker entrypoint for RabbitMQ consumers."""

import json
import logging
from typing import Any

from app.config import settings
from app.queue.rabbitmq_client import RabbitMQClient

logger = logging.getLogger(__name__)


class JobWorker:
    """Worker that consumes job messages from RabbitMQ and processes them.

    TODO: Implement actual job processing logic.
    """

    def __init__(self) -> None:
        """Initialize worker."""
        self.client = RabbitMQClient()

    async def start(self) -> None:
        """Start consuming messages."""
        await self.client.connect()
        await self.client.declare_queue("extraction_jobs")
        await self.client.consume("extraction_jobs", self._on_message)

    def _on_message(
        self, ch: Any, method: Any, properties: Any, body: bytes
    ) -> None:
        """Handle incoming message.

        Args:
            ch: Channel.
            method: Delivery method.
            properties: Message properties.
            body: Message body bytes.
        """
        try:
            message = json.loads(body.decode("utf-8"))
            logger.info("Received job: %s", message)
            # TODO: Dispatch to appropriate service based on job_type
            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as exc:
            logger.exception("Job processing failed: %s", exc)
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)


async def main() -> None:
    """Worker main entrypoint."""
    logging.basicConfig(level=settings.LOG_LEVEL)
    worker = JobWorker()
    await worker.start()


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
