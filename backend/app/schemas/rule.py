"""
FILE: backend/app/schemas/rule.py
PURPOSE: Business rule request/response Pydantic schemas for AKIP no-code rule builder.
PRD SECTION: Section 7.2 (Core Tables - rules), Section 7.4 (rule_condition & rule_action JSON)

WHAT TO BUILD:
- `Condition`: field, operator (==, !=, <, >, <=, >=, contains, in), value.
- `ConditionGroup`: operator (AND/OR) + list of Condition.
- `RuleAction`: action_type (set, derive, validate, reject), target_field, params (JSON).
- `RuleBase`: name, description, rule_type (validation, transformation, enrichment), conditions (ConditionGroup/JSON), actions (list of RuleAction/JSON), priority, is_active, schema_id.
- `RuleCreate`: inherits RuleBase + tenant_id + project_id.
- `RuleUpdate`: optional name, description, conditions, actions, priority, is_active.
- `RuleOut`: id, tenant_id, project_id, schema_id, created_at, updated_at, created_by + RuleBase fields.

KEY REQUIREMENTS:
- Conditions support nested AND/OR groups per PRD Section 7.4.
- Actions support set, derive (expression), validate, reject per PRD.
- Priority integer determines execution order (lower = earlier).
- Rules are scoped to tenant + project + schema.
- `model_config = {"from_attributes": True}` on output schema.

DATA MODELS / SCHEMAS:
- Condition, ConditionGroup, RuleAction, RuleBase, RuleCreate, RuleUpdate, RuleOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] Condition validates field, operator, value.
- [ ] RuleBase validates name, rule_type, conditions, actions.
- [ ] RuleCreate requires tenant_id, project_id, schema_id.
- [ ] RuleUpdate allows partial updates.
- [ ] RuleOut includes all audit fields and schema_id.
- [ ] Output schema supports ORM serialization.

TODO: Replace all stub code below with full working implementation.
"""

"""Rule Pydantic schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class Condition(BaseModel):
    """Single condition for a rule."""

    field: str = Field(..., description="Field to evaluate")
    operator: str = Field(..., description="Comparison operator")
    value: Optional[str] = Field(None, description="Value to compare against")


class Action(BaseModel):
    """Single action for a rule."""

    action_type: str = Field(..., description="Action type (set, transform, reject)")
    target_field: Optional[str] = Field(None, description="Target field")
    params: Optional[dict] = Field(None, description="Action parameters")


class RuleBase(BaseModel):
    """Base rule schema."""

    name: str = Field(..., max_length=255, description="Rule name")
    description: Optional[str] = Field(None, description="Rule description")
    rule_type: str = Field(..., description="Rule type")
    conditions: dict = Field(..., description="Conditions as JSON")
    actions: dict = Field(..., description="Actions as JSON")
    priority: int = Field(default=0, description="Execution priority")
    is_active: bool = Field(default=True, description="Active status")


class RuleCreate(RuleBase):
    """Schema for creating a new rule."""

    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")


class RuleUpdate(BaseModel):
    """Schema for updating a rule."""

    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    conditions: Optional[dict] = None
    actions: Optional[dict] = None
    priority: Optional[int] = None
    is_active: Optional[bool] = None


class RuleOut(RuleBase):
    """Rule output schema."""

    id: int = Field(..., description="Rule ID")
    tenant_id: int = Field(..., description="Tenant ID")
    project_id: int = Field(..., description="Project ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    created_by: Optional[int] = Field(None, description="Creator ID")

    model_config = {"from_attributes": True}
