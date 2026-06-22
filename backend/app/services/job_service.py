"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/job_service.py
PURPOSE: Job business logic service for CRUD, status tracking, and enqueueing.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (jobs table), 9.2 (Agent Graph Flow)

WHAT TO BUILD:
  - get_job(db, job_id) → Retrieve job by ID.
  - list_jobs(db, tenant_id, project_id, skip, limit) → List jobs for a project.
  - create_job(db, payload) → Create and enqueue a new extraction job.
  - update_job(db, job_id, payload) → Update job status/progress.
  - cancel_job(db, job_id) → Cancel a running or pending job.
  - delete_job(db, job_id) → Delete a job record.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - Job constraints: max 7 documents, max 1000 pages per job (configurable via env MAX_DOCUMENTS_PER_JOB, MAX_PAGES_PER_JOB).
  - Status lifecycle: pending → parsing → extracting → validating → reviewing → approved/rejected → completed/failed.
  - mode enum: automated, enterprise_review.
  - configuration JSON: selected rule_ids, mapping_ids, output_template_ids, rag_settings.
  - progress JSON tracks per-stage completion percentages.
  - On creation: insert record with status=pending, publish message to RabbitMQ worker queue.
  - On cancel: update status to cancelled (or failed), notify worker.
  - Track created_by and updated_by.
  - Audit log all create/update/delete/cancel events.

DATA MODELS / SCHEMAS:
  - DB Model: Job (id, tenant_id, project_id, schema_id, name, status, mode, document_ids, configuration, progress, error_log, created_by, updated_by).
  - Pydantic: JobCreate, JobUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Job
  - app.schemas.job

ACCEPTANCE CRITERIA:
  [ ] create_job validates document count and page limits.
  [ ] create_job inserts record and publishes to RabbitMQ.
  [ ] update_job allows status and progress updates.
  [ ] cancel_job stops worker processing and updates status.
  [ ] list_jobs filters by tenant_id + is_deleted=false.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Job
from app.schemas.job import JobCreate, JobUpdate


class JobService:
    """Service for job CRUD, status tracking, and enqueueing."""

    async def get_job(self, db: AsyncSession, job_id: int) -> Optional[Job]:
        """Retrieve job by ID."""
        raise NotImplementedError("TODO")

    async def list_jobs(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[Job]:
        """List jobs for a project."""
        raise NotImplementedError("TODO")

    async def create_job(self, db: AsyncSession, payload: JobCreate) -> Job:
        """Create and enqueue a new job.

        TODO: Insert record, publish to RabbitMQ.
        """
        raise NotImplementedError("TODO")

    async def update_job(
        self, db: AsyncSession, job_id: int, payload: JobUpdate
    ) -> Job:
        """Update job status/progress."""
        raise NotImplementedError("TODO")

    async def cancel_job(self, db: AsyncSession, job_id: int) -> Job:
        """Cancel a running or pending job."""
        raise NotImplementedError("TODO")

    async def delete_job(self, db: AsyncSession, job_id: int) -> None:
        """Delete a job record."""
        raise NotImplementedError("TODO")


job_service = JobService()
