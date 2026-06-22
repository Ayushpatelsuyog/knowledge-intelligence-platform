"""
FILE: backend/app/db/models.py
PURPOSE: All SQLAlchemy ORM models for AKIP multi-tenant SaaS backend.
PRD SECTION: Section 7.2 (Core Tables), Section 7.1 (ORM Base & Mixins)

WHAT TO BUILD:
Complete ORM models for every table defined in PRD Section 7.2:
- Tenant: organizations with plan, slug, status, limits.
- User: tenant-scoped accounts with email (unique per tenant), password_hash (Argon2id), role, status, last_login_at.
- Project: workspaces within a tenant.
- ProjectUser: many-to-many association with role_in_project.
- KnowledgeBase: document collections with status (draft, pending_approval, approved, archived), embedding_model, graph_status, settings, approved_by, approved_at.
- Document: uploaded files with storage_path (MinIO), status (uploaded, parsing, parsed, indexing, pending_approval, approved, rejected, failed), document_type, classification_confidence, parsed_data, metadata, page_count, approved_by, approved_at, rejection_reason.
- Chunk: text chunks mirroring Qdrant payload (content_type: text/table/clause/heading/reference/image_description, page_number, section, metadata, qdrant_id/embedding_id).
- Schema (renamed to avoid keyword conflict): extraction target definitions with fields JSON, version, parent_id, is_active.
- Rule: IF/THEN rules with condition JSON, actions JSON, priority, schema_id, is_active.
- Mapping: field mappings with mapping_type (exact, regex, fuzzy, synonym), source_pattern, target_value, priority, is_active, schema_id.
- OutputTemplate: output format templates with format (json, excel, csv, rest_api, sap_template, erp_template, custom), template_config, file_template, schema_id, is_active.
- Job: extraction jobs with status (pending, parsing, extracting, validating, reviewing, approved, rejected, completed, failed), mode (automated, enterprise_review), document_ids JSON, configuration JSON, progress JSON, error_log.
- Extraction: 3-layer extraction results (raw, normalized, approved) with record_index, data JSON, evidence JSON, confidence, status, approved_by, approved_at, review_comments, version.
- AuditLog: immutable audit entries with action, resource_type, resource_id, old_values, new_values, ip_address, user_agent.

KEY REQUIREMENTS:
- Every table includes tenant_id (FK, NOT NULL, indexed) and is_deleted (soft delete, default False, indexed).
- All tables include created_at, updated_at, created_by, updated_by.
- Relationships use `back_populates` for bidirectional navigation.
- Indexes on common query columns and composite indexes (e.g., tenant_id + status).
- Document statuses and types must match PRD enums exactly.
- Job status and mode must match PRD enums.
- Extraction layer must be one of: raw, normalized, approved.

DATA MODELS / SCHEMAS:
- Base, TenantMixin from app.db.base
- All ORM classes listed above.

DEPENDENCIES:
- datetime, typing
- sqlalchemy (JSON, Boolean, Column, DateTime, ForeignKey, Integer, String, Text, Enum, Float, UniqueConstraint, Index)
- sqlalchemy.orm (relationship, Mapped, mapped_column)
- app.db.base (Base, TenantMixin)

ACCEPTANCE CRITERIA:
- [ ] All PRD Section 7.2 tables modeled as SQLAlchemy ORM classes.
- [ ] Every table has tenant_id, created_at, updated_at, created_by, updated_by, is_deleted.
- [ ] Relationships correctly defined with back_populates.
- [ ] Indexes defined on tenant_id, status, and common query columns.
- [ ] Table names use lowercase; reserved words like "schema" handled (e.g., table_name="schema").
- [ ] Models can be used to generate Alembic migrations.
- [ ] No syntax errors; imports resolve.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform ORM models with relationships, indexes, and foreign keys."""

from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    Enum,
    Float,
    UniqueConstraint,
    Index,
)
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.db.base import Base, TenantMixin


class Tenant(Base):
    """Tenant / Organization model."""

    __tablename__ = "tenant"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    users: Mapped[List["User"]] = relationship("User", back_populates="tenant")
    projects: Mapped[List["Project"]] = relationship("Project", back_populates="tenant")
    knowledge_bases: Mapped[List["KnowledgeBase"]] = relationship(
        "KnowledgeBase", back_populates="tenant"
    )
    documents: Mapped[List["Document"]] = relationship("Document", back_populates="tenant")
    audit_logs: Mapped[List["AuditLog"]] = relationship("AuditLog", back_populates="tenant")


class User(Base):
    """User account model."""

    __tablename__ = "user"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    role: Mapped[str] = mapped_column(
        String(50), default="user", nullable=False, index=True
    )  # super_admin, tenant_admin, user
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    tenant: Mapped["Tenant"] = relationship("Tenant", back_populates="users")
    projects: Mapped[List["Project"]] = relationship(
        "Project", secondary="project_user", back_populates="users"
    )
    audit_logs: Mapped[List["AuditLog"]] = relationship("AuditLog", back_populates="user")


class Project(Base):
    """Project / Workspace model."""

    __tablename__ = "project"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    tenant: Mapped["Tenant"] = relationship("Tenant", back_populates="projects")
    users: Mapped[List["User"]] = relationship(
        "User", secondary="project_user", back_populates="projects"
    )
    knowledge_bases: Mapped[List["KnowledgeBase"]] = relationship(
        "KnowledgeBase", back_populates="project"
    )
    documents: Mapped[List["Document"]] = relationship("Document", back_populates="project")
    jobs: Mapped[List["Job"]] = relationship("Job", back_populates="project")


class ProjectUser(Base):
    """Association table for Project-User many-to-many relationship."""

    __tablename__ = "project_user"

    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), primary_key=True
    )
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("user.id"), primary_key=True
    )
    role_in_project: Mapped[str] = mapped_column(
        String(50), default="member", nullable=False
    )


class KnowledgeBase(Base):
    """Knowledge Base definition model."""

    __tablename__ = "knowledge_base"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(
        String(50), default="draft", nullable=False, index=True
    )  # draft, pending, approved, rejected
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
    created_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )
    updated_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )

    tenant: Mapped["Tenant"] = relationship("Tenant", back_populates="knowledge_bases")
    project: Mapped["Project"] = relationship("Project", back_populates="knowledge_bases")
    documents: Mapped[List["Document"]] = relationship(
        "Document", back_populates="knowledge_base"
    )

    __table_args__ = (
        Index("ix_kb_tenant_project", "tenant_id", "project_id"),
    )


class Document(Base):
    """Document model representing uploaded files."""

    __tablename__ = "document"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    knowledge_base_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("knowledge_base.id"), nullable=True, index=True
    )
    filename: Mapped[str] = mapped_column(String(512), nullable=False)
    original_name: Mapped[str] = mapped_column(String(512), nullable=False)
    mime_type: Mapped[str] = mapped_column(String(128), nullable=False)
    storage_path: Mapped[str] = mapped_column(String(1024), nullable=False)
    status: Mapped[str] = mapped_column(
        String(50), default="uploaded", nullable=False, index=True
    )  # uploaded, processing, approved, rejected
    metadata_json: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
    created_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )
    updated_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    tenant: Mapped["Tenant"] = relationship("Tenant", back_populates="documents")
    project: Mapped["Project"] = relationship("Project", back_populates="documents")
    knowledge_base: Mapped[Optional["KnowledgeBase"]] = relationship(
        "KnowledgeBase", back_populates="documents"
    )
    chunks: Mapped[List["Chunk"]] = relationship("Chunk", back_populates="document")
    jobs: Mapped[List["Job"]] = relationship("Job", back_populates="document")
    extractions: Mapped[List["Extraction"]] = relationship(
        "Extraction", back_populates="document"
    )

    __table_args__ = (
        Index("ix_doc_tenant_status", "tenant_id", "status"),
        Index("ix_doc_project_status", "project_id", "status"),
    )


class Chunk(Base):
    """Document chunk for RAG indexing."""

    __tablename__ = "chunk"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    document_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("document.id"), nullable=False, index=True
    )
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    embedding_id: Mapped[Optional[str]] = mapped_column(
        String(255), nullable=True, index=True
    )
    metadata_json: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    document: Mapped["Document"] = relationship("Document", back_populates="chunks")

    __table_args__ = (
        UniqueConstraint("document_id", "chunk_index", name="uq_chunk_doc_idx"),
    )


class Schema(Base):
    """Extraction schema / target structure definition."""

    __tablename__ = "schema"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    fields: Mapped[dict] = mapped_column(JSON, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    parent_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("schema.id"), nullable=True
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
    created_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )

    project: Mapped["Project"] = relationship("Project")
    mappings: Mapped[List["Mapping"]] = relationship("Mapping", back_populates="schema")
    output_templates: Mapped[List["OutputTemplate"]] = relationship(
        "OutputTemplate", back_populates="schema"
    )


class Rule(Base):
    """Business / extraction rule model."""

    __tablename__ = "rule"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    rule_type: Mapped[str] = mapped_column(
        String(50), nullable=False, index=True
    )  # validation, transformation, enrichment
    conditions: Mapped[dict] = mapped_column(JSON, nullable=False)
    actions: Mapped[dict] = mapped_column(JSON, nullable=False)
    priority: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
    created_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )

    project: Mapped["Project"] = relationship("Project")


class Mapping(Base):
    """Field mapping between source and schema."""

    __tablename__ = "mapping"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    schema_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("schema.id"), nullable=False, index=True
    )
    source_field: Mapped[str] = mapped_column(String(255), nullable=False)
    target_field: Mapped[str] = mapped_column(String(255), nullable=False)
    transform: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    schema: Mapped["Schema"] = relationship("Schema", back_populates="mappings")
    project: Mapped["Project"] = relationship("Project")

    __table_args__ = (
        UniqueConstraint(
            "schema_id", "target_field", name="uq_mapping_schema_target"
        ),
    )


class OutputTemplate(Base):
    """Output formatting template."""

    __tablename__ = "output_template"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    schema_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("schema.id"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    format_type: Mapped[str] = mapped_column(
        String(50), nullable=False, index=True
    )  # json, excel, csv
    template_config: Mapped[dict] = mapped_column(JSON, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
    created_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )

    schema: Mapped["Schema"] = relationship("Schema", back_populates="output_templates")
    project: Mapped["Project"] = relationship("Project")


class Job(Base):
    """Background processing job."""

    __tablename__ = "job"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    document_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("document.id"), nullable=True, index=True
    )
    job_type: Mapped[str] = mapped_column(
        String(50), nullable=False, index=True
    )  # extraction, indexing, export
    status: Mapped[str] = mapped_column(
        String(50), default="pending", nullable=False, index=True
    )  # pending, running, completed, failed, cancelled
    config: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    progress: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    result: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
    started_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )

    project: Mapped["Project"] = relationship("Project", back_populates="jobs")
    document: Mapped[Optional["Document"]] = relationship("Document", back_populates="jobs")


class Extraction(Base):
    """Extracted data result."""

    __tablename__ = "extraction"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("project.id"), nullable=False, index=True
    )
    document_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("document.id"), nullable=False, index=True
    )
    schema_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("schema.id"), nullable=False, index=True
    )
    job_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("job.id"), nullable=True, index=True
    )
    data: Mapped[dict] = mapped_column(JSON, nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    status: Mapped[str] = mapped_column(
        String(50), default="pending", nullable=False, index=True
    )  # pending, approved, rejected
    review_comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reviewed_by: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True
    )
    reviewed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    evidence: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    document: Mapped["Document"] = relationship("Document", back_populates="extractions")
    project: Mapped["Project"] = relationship("Project")

    __table_args__ = (
        Index("ix_extraction_tenant_status", "tenant_id", "status"),
        Index("ix_extraction_doc_schema", "document_id", "schema_id"),
    )


class AuditLog(Base):
    """Audit log entry."""

    __tablename__ = "audit_log"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("tenant.id"), nullable=False, index=True
    )
    user_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("user.id"), nullable=True, index=True
    )
    action: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    resource_type: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    resource_id: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    details: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    tenant: Mapped["Tenant"] = relationship("Tenant", back_populates="audit_logs")
    user: Mapped[Optional["User"]] = relationship("User", back_populates="audit_logs")

    __table_args__ = (
        Index("ix_audit_tenant_action", "tenant_id", "action"),
        Index("ix_audit_user", "user_id"),
        Index("ix_audit_created", "created_at"),
    )
