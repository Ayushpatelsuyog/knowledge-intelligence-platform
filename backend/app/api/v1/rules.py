"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/rules.py
PURPOSE: Business Rule API routes (visual rule builder backend).
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 7.2 (rules table), 8.2

WHAT TO BUILD:
  - GET  /api/v1/rules              → List rules for tenant/project/schema.
  - POST /api/v1/rules              → Create a new business rule.
  - GET  /api/v1/rules/{id}         → Retrieve rule by ID.
  - PUT  /api/v1/rules/{id}         → Update rule.
  - DELETE /api/v1/rules/{id}      → Soft-delete a rule.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Rule engine supports IF/THEN/ELSE with AND/OR conditions.
  - condition JSON: operator (AND/OR), conditions array of {field, operator, value}.
  - actions JSON: array of {action, field, value} where action is set/derive/etc.
  - Priority field controls execution order (lower number = higher priority).
  - is_active flag enables/disables rule without deleting.
  - Only Tenant Admin can create/update/delete; Reviewer can read.

DATA MODELS / SCHEMAS:
  - DB Model: Rule (id, tenant_id, schema_id, name, description, version, condition, actions, priority, is_active, created_by, updated_by).
  - Pydantic: RuleCreate, RuleOut, RuleUpdate.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.rule

ACCEPTANCE CRITERIA:
  [ ] Create stores valid condition and actions JSON.
  [ ] List filtered by tenant_id and optional schema_id.
  [ ] Update preserves version unless condition/actions change (then bump version).
  [ ] Soft-delete sets is_deleted=true.
  [ ] RBAC enforced: Tenant Admin for mutations.
  [ ] Validation rejects invalid condition operators or missing fields.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.rule import RuleCreate, RuleOut, RuleUpdate

router = APIRouter()


@router.get("/", response_model=List[RuleOut])
async def list_rules(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[RuleOut]:
    """List rules for the current project."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement rule list",
    )


@router.post("/", response_model=RuleOut, status_code=status.HTTP_201_CREATED)
async def create_rule(
    payload: RuleCreate,
    db: AsyncSession = Depends(get_db),
) -> RuleOut:
    """Create a new rule."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement rule creation",
    )


@router.get("/{rule_id}", response_model=RuleOut)
async def get_rule(
    rule_id: int,
    db: AsyncSession = Depends(get_db),
) -> RuleOut:
    """Retrieve a rule by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement rule retrieval",
    )


@router.put("/{rule_id}", response_model=RuleOut)
async def update_rule(
    rule_id: int,
    payload: RuleUpdate,
    db: AsyncSession = Depends(get_db),
) -> RuleOut:
    """Update a rule."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement rule update",
    )


@router.delete("/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_rule(
    rule_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a rule."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement rule deletion",
    )
