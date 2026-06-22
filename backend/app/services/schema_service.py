"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/schema_service.py
PURPOSE: Extraction Schema business logic service for CRUD and versioning.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (schemas table), 7.2 (field_definition JSON)

WHAT TO BUILD:
  - get_schema(db, schema_id) → Retrieve schema by ID.
  - list_schemas(db, tenant_id, project_id, skip, limit) → List schemas for a project.
  - create_schema(db, payload) → Create a new schema with version=1.
  - update_schema(db, schema_id, payload) → Update schema; bump version if fields change.
  - clone_schema(db, schema_id) → Clone schema with new id and version=1.
  - delete_schema(db, schema_id) → Soft-delete a schema.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - Schema fields JSON supports types: string, integer, float, boolean, enum, array, date, object.
  - Each field has: id, name, label, type, required, description, validation, default, group, search_hints.
  - Versioning: update increments version if fields array changes; shallow updates (name, description) do not bump version.
  - Clone duplicates schema with new UUID and resets version to 1.
  - is_active flag controls which schema is used for new jobs; enforce at most one active per project (optional).
  - Soft-delete only.
  - Audit log all mutations.

DATA MODELS / SCHEMAS:
  - DB Model: Schema (id, tenant_id, project_id, name, description, fields, version, is_active, created_by, updated_by).
  - Pydantic: SchemaCreate, SchemaUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Schema
  - app.schemas.schema

ACCEPTANCE CRITERIA:
  [ ] create_schema validates fields JSON structure.
  [ ] update_schema bumps version only when fields array changes.
  [ ] clone_schema creates deep copy with new id and version=1.
  [ ] list_schemas filters by tenant_id + is_deleted=false.
  [ ] delete_schema is soft delete only.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Schema
from app.schemas.schema import SchemaCreate, SchemaUpdate


class SchemaService:
    """Service for schema CRUD and versioning."""

    async def get_schema(self, db: AsyncSession, schema_id: int) -> Optional[Schema]:
        """Retrieve schema by ID."""
        raise NotImplementedError("TODO")

    async def list_schemas(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[Schema]:
        """List schemas for a project."""
        raise NotImplementedError("TODO")

    async def create_schema(self, db: AsyncSession, payload: SchemaCreate) -> Schema:
        """Create a new schema."""
        raise NotImplementedError("TODO")

    async def update_schema(
        self, db: AsyncSession, schema_id: int, payload: SchemaUpdate
    ) -> Schema:
        """Update schema (creates new version)."""
        raise NotImplementedError("TODO")

    async def clone_schema(self, db: AsyncSession, schema_id: int) -> Schema:
        """Clone an existing schema."""
        raise NotImplementedError("TODO")

    async def delete_schema(self, db: AsyncSession, schema_id: int) -> None:
        """Soft-delete a schema."""
        raise NotImplementedError("TODO")


schema_service = SchemaService()
