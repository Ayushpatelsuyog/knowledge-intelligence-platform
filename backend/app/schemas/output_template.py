"""
FILE: backend/app/schemas/output_template.py
PURPOSE: Output template request/response Pydantic schemas for AKIP export formatting.
PRD SECTION: Section 7.2 (Core Tables - output_templates), Section 4.1 (High-Level Flow)

WHAT TO BUILD:
- `TemplateBase`: name, format (json, excel, csv, rest_api, sap_template, erp_template, custom), template_config (JSON), file_template (MinIO key), is_active.
- `TemplateCreate`: inherits TemplateBase + tenant_id + project_id + schema_id.
- `TemplateUpdate`: optional name, format, template_config, file_template, is_active.
- `TemplateOut`: id, tenant_id, project_id, schema_id, created_at, updated_at, created_by + TemplateBase fields.
- `TemplateFormat` enum: json, excel, csv, rest_api, sap_template, erp_template, custom.

KEY REQUIREMENTS:
- template_config stores column mappings, formatting rules, API endpoint, headers, etc.
- file_template stores a MinIO key to a stored template file (nullable).
- Scoped to tenant + project + schema.
- Used by the Output Agent to produce final deliverables.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- TemplateBase, TemplateCreate, TemplateUpdate, TemplateOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] TemplateBase validates name and format.
- [ ] TemplateCreate requires tenant_id, project_id, schema_id.
- [ ] TemplateFormat enum matches PRD exactly.
- [ ] TemplateOut includes all audit fields and schema_id.
- [ ] template_config accepts arbitrary JSON dict.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Output Template Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TemplateBase(BaseModel):
    """Base output template schema."""

    name: str = Field(..., max_length=255, description="Template name")
    format_type: str = Field(..., description="Output format (json, excel, csv)")
    template_config: dict = Field(..., description="Template configuration JSON")
    is_active: bool = Field(default=True, description="Active status")


class TemplateCreate(TemplateBase):
    """Schema for creating a new output template."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    schema_id: int = Field(..., description="Schema ID")


class TemplateUpdate(BaseModel):
    """Schema for updating an output template."""

    name: Optional[str] = Field(None, max_length=255)
    format_type: Optional[str] = None
    template_config: Optional[dict] = None
    is_active: Optional[bool] = None


class TemplateOut(TemplateBase):
    """Output template output schema."""

    id: int = Field(..., description="Template ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    schema_id: int = Field(..., description="Schema ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    created_by: Optional[int] = Field(None, description="Creator ID")

    model_config = {"from_attributes": True}
