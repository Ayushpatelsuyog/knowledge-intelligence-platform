"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/projects.py
PURPOSE: Project API routes for tenant-scoped project management.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 8.2

WHAT TO BUILD:
  - GET  /api/v1/projects          → List projects for current tenant.
  - POST /api/v1/projects          → Create a new project (Tenant Admin).
  - GET  /api/v1/projects/{id}     → Retrieve project by ID.
  - PUT  /api/v1/projects/{id}     → Update project details.
  - DELETE /api/v1/projects/{id}   → Soft-delete a project.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce tenant isolation on every query.
  - Tenant Admin can CRUD all projects in tenant.
  - Reviewer/User can read projects they belong to.
  - Respect tenant plan limit: max_projects.
  - Soft-delete with is_deleted=true.
  - Track created_by and updated_by from auth context.

DATA MODELS / SCHEMAS:
  - DB Model: Project (id, tenant_id, name, description, status, settings, created_by, updated_by).
  - Pydantic: ProjectCreate, ProjectOut.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.project

ACCEPTANCE CRITERIA:
  [ ] List returns only projects for the caller's tenant.
  [ ] Create respects tenant max_projects plan limit.
  [ ] Update allows name, description, status, settings changes.
  [ ] Soft-delete sets is_deleted=true and updates updated_at.
  [ ] 403 returned for cross-tenant or unauthorized access.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.project import ProjectCreate, ProjectOut

router = APIRouter()


@router.get("/", response_model=List[ProjectOut])
async def list_projects(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[ProjectOut]:
    """List projects for the current tenant."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement project list",
    )


@router.post("/", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
async def create_project(
    payload: ProjectCreate,
    db: AsyncSession = Depends(get_db),
) -> ProjectOut:
    """Create a new project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement project creation",
    )


@router.get("/{project_id}", response_model=ProjectOut)
async def get_project(
    project_id: int,
    db: AsyncSession = Depends(get_db),
) -> ProjectOut:
    """Retrieve a project by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement project retrieval",
    )


@router.put("/{project_id}", response_model=ProjectOut)
async def update_project(
    project_id: int,
    payload: ProjectCreate,
    db: AsyncSession = Depends(get_db),
) -> ProjectOut:
    """Update a project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement project update",
    )


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    project_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement project deletion",
    )
