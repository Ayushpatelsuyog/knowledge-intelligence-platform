"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/project_service.py
PURPOSE: Project business logic service for tenant-scoped project CRUD.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 7.2 (projects table)

WHAT TO BUILD:
  - get_project(db, project_id) → Retrieve project by ID.
  - list_projects(db, tenant_id, skip, limit) → List projects for a tenant.
  - create_project(db, payload) → Create a new project.
  - update_project(db, project_id, payload) → Update project details.
  - delete_project(db, project_id) → Soft-delete a project.

KEY REQUIREMENTS:
  - All queries must include tenant_id filter.
  - Respect tenant plan limit: max_projects.
  - Track created_by and updated_by from auth context.
  - Status enum: active, archived.
  - Settings JSON is project-specific config.
  - Soft-delete only (is_deleted=true).
  - Audit log all mutations.

DATA MODELS / SCHEMAS:
  - DB Model: Project (id, tenant_id, name, description, status, settings, created_by, updated_by).
  - Pydantic: ProjectCreate.

DEPENDENCIES ALREADY IN FILE:
  - typing.List, typing.Optional
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Project
  - app.schemas.project

ACCEPTANCE CRITERIA:
  [ ] get_project returns None if project not found or belongs to different tenant.
  [ ] create_project checks tenant max_projects limit before inserting.
  [ ] list_projects filters by tenant_id + is_deleted=false.
  [ ] update_project preserves created_at, updates updated_at.
  [ ] delete_project is soft delete only.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Project
from app.schemas.project import ProjectCreate


class ProjectService:
    """Service for project CRUD."""

    async def get_project(self, db: AsyncSession, project_id: int) -> Optional[Project]:
        """Retrieve project by ID.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def list_projects(
        self, db: AsyncSession, tenant_id: int, skip: int = 0, limit: int = 100
    ) -> List[Project]:
        """List projects for a tenant.

        TODO: Implement async DB query.
        """
        raise NotImplementedError("TODO")

    async def create_project(self, db: AsyncSession, payload: ProjectCreate) -> Project:
        """Create a new project.

        TODO: Insert record.
        """
        raise NotImplementedError("TODO")

    async def update_project(
        self, db: AsyncSession, project_id: int, payload: ProjectCreate
    ) -> Project:
        """Update project details.

        TODO: Fetch, apply changes, commit.
        """
        raise NotImplementedError("TODO")

    async def delete_project(self, db: AsyncSession, project_id: int) -> None:
        """Soft-delete a project.

        TODO: Set is_active=False.
        """
        raise NotImplementedError("TODO")


project_service = ProjectService()
