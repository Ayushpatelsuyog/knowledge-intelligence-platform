"""
FILE: backend/app/schemas/mapping.py
PURPOSE: Field mapping / normalization request/response Pydantic schemas for AKIP.
PRD SECTION: Section 7.2 (Core Tables - mappings), Section 4.1 (High-Level Flow - Mapping/Normalization Builder)

WHAT TO BUILD:
- `MappingBase`: name, mapping_type, source_pattern, target_value, priority, is_active.
- `MappingCreate`: inherits MappingBase + tenant_id + project_id + schema_id.
- `MappingUpdate`: optional name, mapping_type, source_pattern, target_value, priority, is_active.
- `MappingOut`: id, tenant_id, project_id, schema_id, created_at, updated_at + MappingBase fields.
- `BulkImportRequest`: CSV/Excel content or list of MappingCreate for bulk import.
- `MappingType` enum: exact, regex, fuzzy, synonym.

KEY REQUIREMENTS:
- Mapping types: exact match, regex substitution, fuzzy matching, synonym replacement.
- Priority determines application order when multiple mappings match.
- Scoped to tenant + project + schema.
- Bulk import endpoint accepts CSV/Excel uploads.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- MappingBase, MappingCreate, MappingUpdate, MappingOut, BulkImportRequest

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] MappingBase validates source_pattern and target_value.
- [ ] MappingCreate requires tenant_id, project_id, schema_id.
- [ ] MappingType enum matches PRD exactly.
- [ ] MappingOut includes all audit fields and schema_id.
- [ ] BulkImportRequest accepts list of mappings or file upload.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Mapping Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class MappingBase(BaseModel):
    """Base field mapping schema."""

    source_field: str = Field(..., max_length=255, description="Source field name")
    target_field: str = Field(..., max_length=255, description="Target field name")
    transform: Optional[str] = Field(None, description="Transform expression")
    is_active: bool = Field(default=True, description="Active status")


class MappingCreate(MappingBase):
    """Schema for creating a new mapping."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    schema_id: int = Field(..., description="Schema ID")


class MappingUpdate(BaseModel):
    """Schema for updating a mapping."""

    source_field: Optional[str] = Field(None, max_length=255)
    target_field: Optional[str] = Field(None, max_length=255)
    transform: Optional[str] = None
    is_active: Optional[bool] = None


class MappingOut(MappingBase):
    """Mapping output schema."""

    id: int = Field(..., description="Mapping ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    schema_id: int = Field(..., description="Schema ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {"from_attributes": True}
