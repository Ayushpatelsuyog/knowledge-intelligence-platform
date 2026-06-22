"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/users.py
PURPOSE: User management API routes within a tenant.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 8.2

WHAT TO BUILD:
  - GET  /api/v1/users          → List users in current tenant (paginated).
  - POST /api/v1/users          → Create a new user (Tenant Admin only).
  - GET  /api/v1/users/{id}     → Retrieve user by ID.
  - PUT  /api/v1/users/{id}     → Update user details / role (Tenant Admin for roles).
  - DELETE /api/v1/users/{id}   → Soft-delete a user.

KEY REQUIREMENTS:
  - tenant_id from authenticated user context; never from request body.
  - Role-based access:
      * Tenant Admin: CRUD all users in tenant.
      * Reviewer/User: can read own profile only.
  - Email must be unique per tenant.
  - Password hashing with Argon2id on creation.
  - Prevent deletion of the last Tenant Admin.
  - Audit log all create/update/delete/role-change events.

DATA MODELS / SCHEMAS:
  - DB Model: User (id, tenant_id, email, password_hash, full_name, role, status, last_login_at).
  - Pydantic: UserCreate, UserOut, UserUpdate.

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.user

ACCEPTANCE CRITERIA:
  [ ] List returns only users from the caller's tenant.
  [ ] Create user hashes password with Argon2id.
  [ ] Email uniqueness enforced per tenant.
  [ ] Role changes restricted to Tenant Admin.
  [ ] Soft-delete only; prevent hard deletes.
  [ ] Return 403 if non-admin tries to access other users.

TODO: Replace all stub code below with full working implementation.
"""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.user import UserCreate, UserOut, UserUpdate

router = APIRouter()


@router.get("/", response_model=List[UserOut])
async def list_users(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> List[UserOut]:
    """List users within the current tenant."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement user list",
    )


@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(
    payload: UserCreate,
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    """Create a new user."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement user creation",
    )


@router.get("/{user_id}", response_model=UserOut)
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    """Retrieve a user by ID."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement user retrieval",
    )


@router.put("/{user_id}", response_model=UserOut)
async def update_user(
    user_id: int,
    payload: UserUpdate,
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    """Update a user."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement user update",
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Soft-delete a user."""
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement user deletion",
    )
