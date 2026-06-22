"""
FILE: backend/app/schemas/schema.py
PURPOSE: Extraction schema (target structure) Pydantic schemas for AKIP no-code schema builder.
PRD SECTION: Section 7.2 (Core Tables - schemas), Section 7.3 (field_definition JSON Schema)

WHAT TO BUILD:
- `FieldDefinition`: name, label, type (string/integer/float/boolean/enum/array/date/object), required, description, validation (min/max/regex), default, group, search_hints.
- `SchemaBase`: name, description, fields (list of FieldDefinition), is_active, version.
- `SchemaCreate`: inherits SchemaBase + tenant_id + project_id + parent_id (for cloning).
- `SchemaUpdate`: optional name, description, fields, is_active.
- `SchemaOut`: id, tenant_id, project_id, version, parent_id, created_at, updated_at, created_by + SchemaBase fields.
- `SchemaCloneRequest`: target name for cloning a schema.

KEY REQUIREMENTS:
- Supported field types: string, integer, float, boolean, enum, array, date, object.
- Validation rules stored as JSON per field (min, max, regex, etc.).
- search_hints is an array of strings to improve RAG retrieval.
- Versioning: each update may increment version; clone creates new schema with parent_id.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- FieldDefinition, SchemaBase, SchemaCreate, SchemaUpdate, SchemaOut, SchemaCloneRequest

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] FieldDefinition validates name, type, required.
- [ ] SchemaBase validates name and fields.
- [ ] SchemaCreate requires tenant_id and project_id.
- [ ] SchemaOut includes version, parent_id, audit fields.
- [ ] Field types match PRD exactly.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Schema (extraction target) Pydantic schemas."""

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class FieldDefinition(BaseModel):
    """Definition of a single schema field."""

    name: str = Field(..., description="Field name")
    field_type: str = Field(..., description="Data type (string, number, date, boolean, etc.)")
    description: Optional[str] = Field(None, description="Field description")
    required: bool = Field(default=True, description="Whether field is required")
    default: Optional[Any] = Field(None, description="Default value")
    validation_rules: Optional[dict] = Field(None, description="Validation rules")


class SchemaBase(BaseModel):
    """Base extraction schema."""

    name: str = Field(..., max_length=255, description="Schema name")
    description: Optional[str] = Field(None, description="Schema description")
    fields: dict = Field(..., description="Field definitions as JSON")
    is_active: bool = Field(default=True, description="Active status")


class SchemaCreate(SchemaBase):
    """Schema for creating a new extraction schema."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    parent_id: Optional[int] = Field(None, description="Parent schema ID for cloning")


class SchemaUpdate(BaseModel):
    """Schema for updating an extraction schema."""

    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    fields: Optional[dict] = None
    is_active: Optional[bool] = None


class SchemaOut(SchemaBase):
    """Extraction schema output."""

    id: int = Field(..., description="Schema ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    version: int = Field(..., description="Schema version")
    parent_id: Optional[int] = Field(None, description="Parent schema ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    created_by: Optional[int] = Field(None, description="Creator ID")

    model_config = {"from_attributes": True}
