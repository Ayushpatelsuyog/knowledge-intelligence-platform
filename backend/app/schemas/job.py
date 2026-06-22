"""
FILE: backend/app/schemas/job.py
PURPOSE: Background job request/response Pydantic schemas for AKIP extraction pipeline.
PRD SECTION: Section 7.2 (Core Tables - jobs), Section 8.2 (Core CRUD Endpoints), Section 9 (Multi-Agent Pipeline)

WHAT TO BUILD:
- `JobConfig`: schema_id, template_id, rule_ids, mapping_ids, output_template_ids, rag_settings (vector_top_k, bm25_top_k, graph_hops, enable_historical, enable_multi_hop).
- `JobStatus`: status, progress (0-100), error_message.
- `JobBase`: name, status, mode (automated, enterprise_review), document_ids (list), configuration (JobConfig/JSON), progress, result, error_message.
- `JobCreate`: inherits JobBase + tenant_id + project_id.
- `JobUpdate`: optional status, progress, result, error_message.
- `JobOut`: id, tenant_id, project_id, created_at, updated_at, started_at, completed_at, created_by + JobBase fields.
- `JobStatusEnum`: pending, parsing, extracting, validating, reviewing, approved, rejected, completed, failed.
- `JobModeEnum`: automated, enterprise_review.

KEY REQUIREMENTS:
- Jobs process up to 7 documents and 1000 pages per job (PRD 14.3).
- Configuration JSON stores selected rules, mappings, templates, RAG settings.
- Progress JSON tracks per-stage progress.
- SSE/WebSocket pushes real-time status updates.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- JobConfig, JobStatus, JobBase, JobCreate, JobUpdate, JobOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] JobBase validates name and document_ids (max 7 per PRD).
- [ ] JobCreate requires tenant_id and project_id.
- [ ] JobStatusEnum and JobModeEnum match PRD exactly.
- [ ] JobOut includes all audit timestamps (created_at, updated_at, started_at, completed_at).
- [ ] Progress is a float between 0 and 100.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Job Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class JobConfig(BaseModel):
    """Job configuration schema."""

    schema_id: Optional[int] = Field(None, description="Target schema ID")
    template_id: Optional[int] = Field(None, description="Output template ID")
    options: Optional[dict] = Field(None, description="Additional options")


class JobStatus(BaseModel):
    """Job status schema."""

    status: str = Field(..., description="Current status")
    progress: float = Field(default=0.0, ge=0.0, le=100.0, description="Progress percentage")
    error_message: Optional[str] = Field(None, description="Error message if failed")


class JobBase(BaseModel):
    """Base job schema."""

    job_type: str = Field(..., description="Job type (extraction, indexing, export)")
    status: str = Field(default="pending", description="Job status")
    config: Optional[dict] = Field(None, description="Job configuration JSON")
    progress: float = Field(default=0.0, description="Progress percentage")
    result: Optional[dict] = Field(None, description="Job result JSON")
    error_message: Optional[str] = Field(None, description="Error message")


class JobCreate(JobBase):
    """Schema for creating a new job."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    document_id: Optional[int] = Field(None, description="Document ID")


class JobUpdate(BaseModel):
    """Schema for updating a job."""

    status: Optional[str] = None
    progress: Optional[float] = None
    result: Optional[dict] = None
    error_message: Optional[str] = None


class JobOut(JobBase):
    """Job output schema."""

    id: int = Field(..., description="Job ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    document_id: Optional[int] = Field(None, description="Document ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    started_at: Optional[datetime] = Field(None, description="Start timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")
    created_by: Optional[int] = Field(None, description="Creator ID")

    model_config = {"from_attributes": True}
