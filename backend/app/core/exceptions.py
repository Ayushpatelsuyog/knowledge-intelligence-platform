"""
FILE: backend/app/core/exceptions.py
PURPOSE: Custom HTTP exception hierarchy for AKIP multi-tenant SaaS backend.
PRD SECTION: Section 6.1 (Project Structure), implied by Section 8 (API Design)

WHAT TO BUILD:
- `AppException(HTTPException)`: base custom exception with `status_code`, `detail`, and `code` attributes.
- `NotFoundException(AppException)`: 404 default for missing resources.
- `ConflictException(AppException)`: 409 default for duplicate/conflicting resources.
- `UnauthorizedException(AppException)`: 401 default for authentication failures.
- `ForbiddenException(AppException)`: 403 default for authorization failures.
- `ValidationException(AppException)`: 422 default for input validation failures.

KEY REQUIREMENTS:
- Base class must accept `status_code`, `detail`, `code` and pass `status_code`/`detail` to HTTPException.
- Subclasses provide sensible defaults but allow override via constructor args.
- These integrate with FastAPI exception handlers (see app/main.py).

DATA MODELS / SCHEMAS: None.

DEPENDENCIES: fastapi (HTTPException, status)

ACCEPTANCE CRITERIA:
- [ ] `AppException` stores `status_code`, `detail`, `code`.
- [ ] `NotFoundException("User")` produces status 404, detail "User not found", code "not_found".
- [ ] `ConflictException("Duplicate email")` produces status 409, code "conflict".
- [ ] `UnauthorizedException()` produces status 401, code "unauthorized".
- [ ] `ForbiddenException()` produces status 403, code "forbidden".
- [ ] `ValidationException()` produces status 422, code "validation_error".
- [ ] All classes can be raised and caught as `AppException`.

TODO: Replace all stub code below with full working implementation.
"""

"""Custom HTTP exceptions for Platform."""

from fastapi import HTTPException, status


class AppException(HTTPException):
    """Base custom exception for Platform backend.

    Attributes:
        status_code: HTTP status code.
        detail: Human-readable error message.
        code: Machine-readable error code.
    """

    def __init__(
        self,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail: str = "Platform server error",
        code: str = "internal_error",
    ) -> None:
        super().__init__(status_code=status_code, detail=detail)
        self.code = code


class NotFoundException(AppException):
    """Raised when a requested resource is not found."""

    def __init__(self, resource: str = "Resource") -> None:
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{resource} not found",
            code="not_found",
        )


class ConflictException(AppException):
    """Raised when a resource conflict occurs (e.g., duplicate)."""

    def __init__(self, detail: str = "Resource conflict") -> None:
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail,
            code="conflict",
        )


class UnauthorizedException(AppException):
    """Raised when authentication/authorization fails."""

    def __init__(self, detail: str = "Unauthorized") -> None:
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            code="unauthorized",
        )


class ForbiddenException(AppException):
    """Raised when the user lacks permissions."""

    def __init__(self, detail: str = "Forbidden") -> None:
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
            code="forbidden",
        )


class ValidationException(AppException):
    """Raised when input validation fails."""

    def __init__(self, detail: str = "Validation error") -> None:
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=detail,
            code="validation_error",
        )
