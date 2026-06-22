"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/mapping_service.py
PURPOSE: Field Mapping / Normalization business logic service for CRUD and bulk import.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (mappings table)

WHAT TO BUILD:
  - get_mapping(db, mapping_id) → Retrieve mapping by ID.
  - list_mappings(db, tenant_id, project_id, skip, limit) → List mappings for a project.
  - create_mapping(db, payload) → Create a new mapping.
  - update_mapping(db, mapping_id, payload) → Update mapping.
  - delete_mapping(db, mapping_id) → Delete a mapping.
  - bulk_import(db, file, schema_id) → Parse Excel/CSV and create mappings in a transaction.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - mapping_type enum: exact, regex, fuzzy, synonym.
  - source_pattern: original value or regex pattern; validate regex if mapping_type=regex.
  - target_value: normalized value.
  - Priority field for conflict resolution (lower = higher priority).
  - bulk_import parses uploaded file, validates rows, creates mappings atomically.
  - is_active flag to enable/disable individual mappings.
  - Audit log all mutations.

DATA MODELS / SCHEMAS:
  - DB Model: Mapping (id, tenant_id, name, mapping_type, source_pattern, target_value, priority, is_active).
  - Pydantic: MappingCreate, MappingUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - fastapi.UploadFile
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Mapping
  - app.schemas.mapping

ACCEPTANCE CRITERIA:
  [ ] create_mapping validates regex patterns when mapping_type=regex.
  [ ] bulk_import handles Excel/CSV and returns success/error counts.
  [ ] list_mappings filters by tenant_id + is_active.
  [ ] update_mapping preserves priority or allows reordering.
  [ ] delete_mapping hard-deletes (mappings are configuration, not audit-critical).
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Mapping
from app.schemas.mapping import MappingCreate, MappingUpdate


class MappingService:
    """Service for field mapping CRUD and bulk import."""

    async def get_mapping(self, db: AsyncSession, mapping_id: int) -> Optional[Mapping]:
        """Retrieve mapping by ID."""
        raise NotImplementedError("TODO")

    async def list_mappings(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[Mapping]:
        """List mappings for a project."""
        raise NotImplementedError("TODO")

    async def create_mapping(self, db: AsyncSession, payload: MappingCreate) -> Mapping:
        """Create a new mapping."""
        raise NotImplementedError("TODO")

    async def update_mapping(
        self, db: AsyncSession, mapping_id: int, payload: MappingUpdate
    ) -> Mapping:
        """Update a mapping."""
        raise NotImplementedError("TODO")

    async def delete_mapping(self, db: AsyncSession, mapping_id: int) -> None:
        """Delete a mapping."""
        raise NotImplementedError("TODO")

    async def bulk_import(self, db: AsyncSession, file: UploadFile, schema_id: int) -> List[Mapping]:
        """Bulk import mappings from Excel/CSV.

        TODO: Parse file, validate, create mappings.
        """
        raise NotImplementedError("TODO")


mapping_service = MappingService()
