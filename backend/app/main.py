"""
FILE: backend/app/main.py
PURPOSE: FastAPI application factory and lifespan manager for AKIP multi-tenant SaaS backend.
PRD SECTION: Section 6.1 (Project Structure), Section 8 (API Design), Section 14.1 (Local Development)

WHAT TO BUILD:
- FastAPI application factory (`create_app()`) that configures:
  - Lifespan startup/shutdown: initialize and gracefully close connections (Redis, RabbitMQ, Qdrant, Neo4j, MinIO).
  - CORS middleware using `settings.CORS_ORIGINS_LIST`.
  - Custom exception handler for `AppException` returning JSON with `detail` and `code`.
  - Inclusion of all API v1 routers with correct prefixes and tags.
  - Health check endpoint at `/health`.

KEY REQUIREMENTS:
- Use `@asynccontextmanager` lifespan for startup/shutdown (no heavy side-effects on module import).
- All API routers mounted under `/api/v1`.
- Health check returns `{"status": "ok", "service": settings.APP_NAME}`.
- CORS allowed origins, credentials, methods, headers configured from settings.

DATA MODELS / SCHEMAS: None directly in this file.

DEPENDENCIES:
- contextlib, typing, fastapi, fastapi.middleware.cors, fastapi.responses.JSONResponse
- app.api.v1 routers (auth, tenants, users, projects, knowledge_bases, documents, schemas, rules, mappings, output_templates, jobs, outputs, review, audit_logs)
- app.config.settings
- app.core.exceptions.AppException

ACCEPTANCE CRITERIA:
- [ ] `create_app()` returns a configured FastAPI instance.
- [ ] Lifespan startup initializes external service connections.
- [ ] Lifespan shutdown closes connections gracefully.
- [ ] CORS middleware added with origins from settings.
- [ ] AppException handler returns `{"detail": ..., "code": ...}` with correct status code.
- [ ] All v1 routers included with `/api/v1` prefix and correct tags.
- [ ] `/health` endpoint returns status JSON.
- [ ] Uvicorn command `uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload` works.

TODO: Replace all stub code below with full working implementation.
"""

"""Platform Backend FastAPI application factory."""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import auth, tenants, users, projects, knowledge_bases, documents
from app.api.v1 import schemas as schema_router
from app.api.v1 import rules, mappings, output_templates, jobs, outputs, review
from app.api.v1 import audit_logs
from app.config import settings
from app.core.exceptions import AppException


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan handler.

    Handles startup and shutdown events.
    """
    # Startup
    # TODO: Initialize connections (Redis, RabbitMQ, Qdrant, Neo4j, MinIO)
    yield
    # Shutdown
    # TODO: Close connections gracefully


def create_app() -> FastAPI:
    """Create and configure the FastAPI application.

    Returns:
        Configured FastAPI application instance.
    """
    app = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
        description="Platform - AI Knowledge Intelligence Platform API",
        lifespan=lifespan,
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS_LIST,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Exception handler for custom Platform exceptions
    @app.exception_handler(AppException)
    async def Platform_exception_handler(request: Request, exc: AppException) -> JSONResponse:
        """Handle Platform custom exceptions."""
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail, "code": exc.code},
        )

    # Include API routers
    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(tenants.router, prefix="/api/v1/tenants", tags=["tenants"])
    app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
    app.include_router(projects.router, prefix="/api/v1/projects", tags=["projects"])
    app.include_router(
        knowledge_bases.router, prefix="/api/v1/knowledge-bases", tags=["knowledge-bases"]
    )
    app.include_router(documents.router, prefix="/api/v1/documents", tags=["documents"])
    app.include_router(schema_router.router, prefix="/api/v1/schemas", tags=["schemas"])
    app.include_router(rules.router, prefix="/api/v1/rules", tags=["rules"])
    app.include_router(mappings.router, prefix="/api/v1/mappings", tags=["mappings"])
    app.include_router(
        output_templates.router, prefix="/api/v1/output-templates", tags=["output-templates"]
    )
    app.include_router(jobs.router, prefix="/api/v1/jobs", tags=["jobs"])
    app.include_router(outputs.router, prefix="/api/v1/outputs", tags=["outputs"])
    app.include_router(review.router, prefix="/api/v1/review", tags=["review"])
    app.include_router(audit_logs.router, prefix="/api/v1/audit-logs", tags=["audit-logs"])

    @app.get("/health", tags=["health"])
    async def health_check() -> dict:
        """Health check endpoint."""
        return {"status": "ok", "service": settings.APP_NAME}

    return app


app = create_app()
