"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/output_templates.py
PURPOSE: Output Template API routes for export formatting.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 7.2 (output_templates table), 8.2

WHAT TO BUILD:
  - GET  /api/v1/output-templates              → List templates for tenant/project.
  - POST /api/v1/output-templates              → Create a new output template.
  - GET  /api/v1/output-templates/{id}         → Retrieve template by ID.
  - PUT  /api/v1/output-templates/{id}         → Update template.
  - DELETE /api/v1/output-templates/{id}      → Soft-delete a template.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - format enum: json, excel, csv, rest_api, sap_template, erp_template, custom.
  - template_config JSON stores column mappings, formatting rules, API endpoint config, etc.
  - file_template stores MinIO key to uploaded template file (nullable).
  - Only Tenant Admin can create/update/delete; Reviewer can read.
  - is_active flag to enable/disable template.

DATA MODELS / SCHEMAS:
  - DB Model: OutputTemplate (id, tenant_id, schema_id, name, format, template_config, file_template, is_active).
  - Pydantic: TemplateCreate, TemplateOut, TemplateUpdate.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.output_template

ACCEPTANCE CRITERIA:
  [ ] Create stores valid template_config JSON.
  [ ] List filtered by tenant_id + is_deleted=false.
  [ ] Update allows changing format, config, and file_template.
  [ ] Soft-delete sets is_deleted=true.
  [ ] RBAC enforced: Tenant Admin for mutations.
  [ ] Validation ensures template_config matches selected format schema.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.output_template import TemplateCreate, TemplateOut, TemplateUpdate

router = APIRouter()


@router.get("/", response_model=List[TemplateOut])
async def list_templates(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[TemplateOut]:
    """List output templates for the current project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement template list",
    )


@router.post("/", response_model=TemplateOut, status_code=status.HTTP_201_CREATED)
async def create_template(
    payload: TemplateCreate,
    db: AsyncSession = Depends(get_db),
) -> TemplateOut:
    """Create a new output template."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement template creation",
    )


@router.get("/{template_id}", response_model=TemplateOut)
async def get_template(
    template_id: int,
    db: AsyncSession = Depends(get_db),
) -> TemplateOut:
    """Retrieve an output template by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement template retrieval",
    )


@router.put("/{template_id}", response_model=TemplateOut)
async def update_template(
    template_id: int,
    payload: TemplateUpdate,
    db: AsyncSession = Depends(get_db),
) -> TemplateOut:
    """Update an output template."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement template update",
    )


@router.delete("/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_template(
    template_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete an output template."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement template deletion",
    )
