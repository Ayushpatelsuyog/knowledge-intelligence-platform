"""
FILE: backend/app/schemas/auth.py
PURPOSE: Authentication request/response Pydantic schemas for AKIP backend.
PRD SECTION: Section 8.1 (Authentication)

WHAT TO BUILD:
- `LoginRequest`: email + password login payload. Password minimum 8 chars (PRD says min 12 in production; align with policy).
- `TokenResponse`: access_token, refresh_token, token_type="bearer", expires_in.
- `RefreshRequest`: refresh_token payload.
- `PasswordResetRequest`: email for initiating password reset (if needed).
- `ChangePasswordRequest`: old_password + new_password (if needed).

KEY REQUIREMENTS:
- Use Pydantic v2 BaseModel with Field descriptions.
- Email must be valid format.
- Password must meet policy (min 12 chars, mixed case, number, symbol per PRD 13.1).
- TokenResponse `expires_in` is access token expiration in seconds.

DATA MODELS / SCHEMAS:
- LoginRequest, TokenResponse, RefreshRequest

DEPENDENCIES: pydantic (BaseModel, Field, EmailStr)

ACCEPTANCE CRITERIA:
- [ ] LoginRequest validates email and password presence.
- [ ] Password meets minimum length and complexity rules.
- [ ] TokenResponse includes access_token, refresh_token, token_type, expires_in.
- [ ] RefreshRequest validates refresh_token presence.
- [ ] All schemas have descriptive Field metadata.

TODO: Replace all stub code below with full working implementation.
"""

"""Authentication-related Pydantic schemas."""

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """User login request payload."""

    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=8, description="User password")


class TokenResponse(BaseModel):
    """Token response after successful authentication."""

    access_token: str = Field(..., description="JWT access token")
    refresh_token: str = Field(..., description="JWT refresh token")
    token_type: str = Field(default="bearer", description="Token type")
    expires_in: int = Field(..., description="Access token expiration in seconds")


class RefreshRequest(BaseModel):
    """Token refresh request payload."""

    refresh_token: str = Field(..., description="Valid JWT refresh token")
