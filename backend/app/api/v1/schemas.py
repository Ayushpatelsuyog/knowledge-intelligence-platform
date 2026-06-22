"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/schemas.py
PURPOSE: Extraction Schema API routes (visual schema builder backend).
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 7.2 (schemas table), 8.2

WHAT TO BUILD:
  - GET  /api/v1/schemas              → List schemas for tenant/project.
  - POST /api/v1/schemas              → Create a new extraction schema.
  - GET  /api/v1/schemas/{id}         → Retrieve schema by ID.
  - PUT  /api/v1/schemas/{id}         → Update schema (creates new version on fields change).
  - POST /api/v1/schemas/{id}/clone   → Clone schema with new version.
  - DELETE /api/v1/schemas/{id}      → Soft-delete a schema.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Schema fields JSON supports: string, integer, float, boolean, enum, array, date, object.
  - Each field has: id, name, label, type, required, description, validation, default, group, search_hints.
  - Versioning: update increments version if fields change; clone creates new schema with version=1.
  - Only Tenant Admin can create/update/delete; Reviewer/User can read.
  - is_active flag controls which schema is used for new jobs.

DATA MODELS / SCHEMAS:
  - DB Model: Schema (id, tenant_id, project_id, name, description, fields, version, is_active, created_by, updated_by).
  - Pydantic: SchemaCreate, SchemaOut, SchemaUpdate.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.schema

ACCEPTANCE CRITERIA:
  [ ] Create stores valid fields JSON and sets version=1.
  [ ] Update increments version when fields array changes.
  [ ] Clone duplicates schema with new id and version=1.
  [ ] List filtered by tenant_id + is_deleted=false.
  [ ] Only one is_active=true schema per project (optional enforcement).
  [ ] RBAC enforced: Tenant Admin for mutations, others read-only.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.schema import SchemaCreate, SchemaOut, SchemaUpdate

router = APIRouter()


@router.get("/", response_model=List[SchemaOut])
async def list_schemas(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[SchemaOut]:
    """List extraction schemas for the current project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement schema list",
    )


@router.post("/", response_model=SchemaOut, status_code=status.HTTP_201_CREATED)
async def create_schema(
    payload: SchemaCreate,
    db: AsyncSession = Depends(get_db),
) -> SchemaOut:
    """Create a new extraction schema."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement schema creation",
    )


@router.get("/{schema_id}", response_model=SchemaOut)
async def get_schema(
    schema_id: int,
    db: AsyncSession = Depends(get_db),
) -> SchemaOut:
    """Retrieve a schema by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement schema retrieval",
    )


@router.put("/{schema_id}", response_model=SchemaOut)
async def update_schema(
    schema_id: int,
    payload: SchemaUpdate,
    db: AsyncSession = Depends(get_db),
) -> SchemaOut:
    """Update an extraction schema (creates new version)."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement schema update",
    )


@router.post("/{schema_id}/clone", response_model=SchemaOut)
async def clone_schema(
    schema_id: int,
    db: AsyncSession = Depends(get_db),
) -> SchemaOut:
    """Clone an existing schema with new version."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement schema cloning",
    )


@router.delete("/{schema_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_schema(
    schema_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a schema."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement schema deletion",
    )
