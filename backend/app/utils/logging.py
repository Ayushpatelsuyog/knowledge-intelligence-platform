"""
FILE: backend/app/utils/logging.py
PURPOSE: Structured logging configuration for the backend.

PRD SECTION REFERENCE: Section 4.2 - Technology Stack; Section 13.4 - Audit Logging

WHAT TO BUILD:
- configure_logging(): sets up the root logger with appropriate formatters and handlers.
- Support two modes:
  1. Development: plain text format with color.
  2. Production: JSON structured logs (using python-json-logger) for ingestion into log aggregation.
- Add a correlation_id filter so every log line includes a request/job correlation ID.
- Add log level from settings.LOG_LEVEL.

KEY REQUIREMENTS:
- All log output should go to stdout (for container-friendly environments).
- JSON format in production must include: timestamp, level, logger_name, message, correlation_id, tenant_id (if available).
- configure_logging must be idempotent (safe to call multiple times).
- Handlers must not duplicate output.

DATA MODELS / SCHEMAS USED:
- None directly.

DEPENDENCIES (already in file):
- logging, sys
- app.config.settings
- python-json-logger (expected in production)

ACCEPTANCE CRITERIA:
- [ ] configure_logging sets root logger level from settings.LOG_LEVEL.
- [ ] Development mode outputs plain text to stdout.
- [ ] Production mode outputs JSON to stdout with timestamp, level, name, message, correlation_id.
- [ ] Calling configure_logging twice does not duplicate handlers.
- [ ] All loggers in the app use the configured root formatter.

TODO: Replace all stub code below with full working implementation.
"""

"""Logging configuration for Platform."""

import logging
import sys

from app.config import settings


def configure_logging() -> None:
    """Configure root logger with structured formatting.

    TODO: Add JSON formatter for production environments.
    """
    level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
