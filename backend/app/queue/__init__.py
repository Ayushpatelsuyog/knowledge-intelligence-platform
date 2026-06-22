"""
FILE: backend/app/queue/__init__.py
PURPOSE: Package initializer for the RabbitMQ message queue and background worker.

PRD SECTION REFERENCE: Section 4.2 - Technology Stack (RabbitMQ); Section 11.1 - Ingestion Pipeline

WHAT TO BUILD:
- This package contains the RabbitMQ async client and the background job worker.
- RabbitMQ is used for queuing document parsing jobs and extraction jobs.
- Worker consumes messages and dispatches them to the appropriate service.

KEY REQUIREMENTS:
- Queues must be durable.
- Messages should be JSON-encoded.
- Worker must ack on success, nack (without requeue) on permanent failure.
- Job types: "document_parse", "extraction_run".

DATA MODELS / SCHEMAS USED:
- Message schema: {job_type, tenant_id, payload: {...}, created_at}

DEPENDENCIES (already present in package):
- app.queue.rabbitmq_client.RabbitMQClient
- app.queue.worker.JobWorker

ACCEPTANCE CRITERIA:
- [ ] Package imports do not fail.
- [ ] RabbitMQClient and JobWorker are importable.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform message queue package."
