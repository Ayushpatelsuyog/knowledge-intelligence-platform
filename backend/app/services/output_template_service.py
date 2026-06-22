"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/output_template_service.py
PURPOSE: Output Template business logic service for CRUD.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (output_templates table)

WHAT TO BUILD:
  - get_template(db, template_id) → Retrieve template by ID.
  - list_templates(db, tenant_id, project_id, skip, limit) → List templates for a project.
  - create_template(db, payload) → Create a new output template.
  - update_template(db, template_id, payload) → Update template.
  - delete_template(db, template_id) → Soft-delete a template.

KEY REQUIREMENTS:
  - tenant_id must be present in all queries.
  - format enum: json, excel, csv, rest_api, sap_template, erp_template, custom.
  - template_config JSON stores column mappings, formatting rules, API endpoint config, etc.
  - file_template stores MinIO key to uploaded template file (nullable).
  - is_active flag to enable/disable template without deleting.
  - Validate template_config structure against selected format.
  - Soft-delete only.
  - Audit log all mutations.

DATA MODELS / SCHEMAS:
  - DB Model: OutputTemplate (id, tenant_id, schema_id, name, format, template_config, file_template, is_active).
  - Pydantic: TemplateCreate, TemplateUpdate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.OutputTemplate
  - app.schemas.output_template

ACCEPTANCE CRITERIA:
  [ ] create_template validates template_config JSON.
  [ ] list_templates filters by tenant_id + is_deleted=false.
  [ ] update_template allows changing format, config, and file_template.
  [ ] delete_template is soft delete only.
  [ ] get_template returns None if not found or cross-tenant.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import OutputTemplate
from app.schemas.output_template import TemplateCreate, TemplateUpdate


class OutputTemplateService:
    """Service for output template CRUD."""

    async def get_template(self, db: AsyncSession, template_id: int) -> Optional[OutputTemplate]:
        """Retrieve template by ID."""
        raise NotImplementedError("TODO")

    async def list_templates(
        self, db: AsyncSession, tenant_id: int, project_id: int, skip: int = 0, limit: int = 100
    ) -> List[OutputTemplate]:
        """List templates for a project."""
        raise NotImplementedError("TODO")

    async def create_template(self, db: AsyncSession, payload: TemplateCreate) -> OutputTemplate:
        """Create a new output template."""
        raise NotImplementedError("TODO")

    async def update_template(
        self, db: AsyncSession, template_id: int, payload: TemplateUpdate
    ) -> OutputTemplate:
        """Update an output template."""
        raise NotImplementedError("TODO")

    async def delete_template(self, db: AsyncSession, template_id: int) -> None:
        """Soft-delete a template."""
        raise NotImplementedError("TODO")


output_template_service = OutputTemplateService()
