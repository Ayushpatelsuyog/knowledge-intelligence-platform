"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/jobs.py
PURPOSE: Job API routes for extraction job lifecycle and real-time progress.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 7.2 (jobs table), 8.2, 8.3

WHAT TO BUILD:
  - GET  /api/v1/jobs                  → List jobs for tenant/project.
  - POST /api/v1/jobs                  → Create and enqueue a new extraction job.
  - GET  /api/v1/jobs/{id}             → Retrieve job by ID.
  - GET  /api/v1/jobs/{id}/status      → Get job status and per-stage progress.
  - PUT  /api/v1/jobs/{id}             → Update job (e.g., cancel).
  - GET  /api/v1/jobs/{id}/events      → SSE endpoint for real-time progress updates.
  - DELETE /api/v1/jobs/{id}          → Cancel/delete a job.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Job constraints: max 7 documents, max 1000 pages per job (configurable via env).
  - Status lifecycle: pending → parsing → extracting → validating → reviewing → approved/rejected → completed/failed.
  - mode enum: automated, enterprise_review.
  - configuration JSON: selected rule_ids, mapping_ids, output_template_ids, rag_settings.
  - On creation, publish to RabbitMQ worker queue; update status to pending.
  - SSE endpoint streams progress from Redis pub/sub or polling.
  - Track created_by and updated_by.

DATA MODELS / SCHEMAS:
  - DB Model: Job (id, tenant_id, project_id, schema_id, name, status, mode, document_ids, configuration, progress, error_log, created_by, updated_by).
  - Pydantic: JobCreate, JobOut, JobStatus, JobUpdate.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status, StreamingResponse)
  - typing.List, typing.AsyncGenerator
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.job

ACCEPTANCE CRITERIA:
  [ ] Create validates document count and page limits.
  [ ] Create queues job via RabbitMQ and returns job ID.
  [ ] Status endpoint returns current stage and progress JSON.
  [ ] SSE endpoint emits events in text/event-stream format.
  [ ] Cancel updates status and stops worker processing.
  [ ] RBAC enforced per Permission Matrix (User can create, Reviewer can read/update).

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, AsyncGenerator

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.job import JobCreate, JobOut, JobStatus, JobUpdate

router = APIRouter()


@router.get("/", response_model=List[JobOut])
async def list_jobs(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[JobOut]:
    """List jobs for the current project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement job list",
    )


@router.post("/", response_model=JobOut, status_code=status.HTTP_201_CREATED)
async def create_job(
    payload: JobCreate,
    db: AsyncSession = Depends(get_db),
) -> JobOut:
    """Create and enqueue a new job."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement job creation",
    )


@router.get("/{job_id}", response_model=JobOut)
async def get_job(
    job_id: int,
    db: AsyncSession = Depends(get_db),
) -> JobOut:
    """Retrieve a job by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement job retrieval",
    )


@router.get("/{job_id}/status", response_model=JobStatus)
async def get_job_status(
    job_id: int,
    db: AsyncSession = Depends(get_db),
) -> JobStatus:
    """Get current job status and progress."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement job status",
    )


@router.put("/{job_id}", response_model=JobOut)
async def update_job(
    job_id: int,
    payload: JobUpdate,
    db: AsyncSession = Depends(get_db),
) -> JobOut:
    """Update a job (e.g., cancel)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement job update",
    )


async def _job_events(job_id: int) -> AsyncGenerator[str, None]:
    """Generate SSE events for job progress.

    TODO: Connect to Redis pub/sub or job state polling.
    """
    import asyncio

    yield f"data: {{\"job_id\": {job_id}, \"status\": \"started\"}}\n\n"
    await asyncio.sleep(1)
    yield f"data: {{\"job_id\": {job_id}, \"progress\": 50}}\n\n"
    await asyncio.sleep(1)
    yield f"data: {{\"job_id\": {job_id}, \"status\": \"completed\"}}\n\n"


@router.get("/{job_id}/events")
async def job_events(job_id: int) -> StreamingResponse:
    """SSE endpoint for real-time job progress updates."""
    return StreamingResponse(
        _job_events(job_id),
        media_type="text/event-stream",
    )


@router.delete("/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_job(
    job_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Cancel/delete a job."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement job deletion",
    )
