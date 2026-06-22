"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/output_service.py
PURPOSE: Output / Export business logic service for formatting and delivering extraction results.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (extractions, output_templates tables), 8.2 (Outputs)

WHAT TO BUILD:
  - export_results(db, payload) → Export extraction results to requested format; return MinIO download URL.
  - format_as_json(extractions) → Format extractions as JSON.
  - format_as_excel(extractions, template) → Format extractions as Excel file using openpyxl/pandas.
  - format_as_csv(extractions, template) → Format extractions as CSV file.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Supported formats: json, excel, csv, rest_api, sap_template, erp_template, custom.
  - Apply OutputTemplate column mappings and formatting rules.
  - Generate file, upload to MinIO, return pre-signed download URL.
  - Export approved layer only (unless explicitly requested otherwise).
  - Include evidence metadata in JSON export (optional flag).
  - Audit log every export action with format, record count, and download URL.

DATA MODELS / SCHEMAS:
  - DB Models: Extraction, OutputTemplate.
  - Pydantic: ExportRequest.

DEPENDENCIES ALREADY IN FILE:
  - typing.Any, typing.List
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models (Extraction, OutputTemplate)
  - app.schemas.output

ACCEPTANCE CRITERIA:
  [ ] export_results applies selected OutputTemplate configuration.
  [ ] export_results uploads generated file to MinIO and returns URL.
  [ ] format_as_json produces valid JSON with record_index, data, evidence.
  [ ] format_as_excel produces .xlsx with correct columns and formatting.
  [ ] format_as_csv produces RFC-4180 compliant CSV.
  [ ] All methods use async SQLAlchemy queries and async MinIO uploads.

TODO: Replace all stub code below with full working implementation.
"""

from typing import Any, List

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Extraction, OutputTemplate
from app.schemas.output import ExportRequest


class OutputService:
    """Service for formatting and exporting extraction results."""

    async def export_results(
        self,
        db: AsyncSession,
        payload: ExportRequest,
    ) -> str:
        """Export extraction results to requested format.

        Returns:
            URL or path to generated file.

        TODO: Apply template, generate file, upload to MinIO, return URL.
        """
        raise NotImplementedError("TODO")

    async def format_as_json(self, extractions: List[Extraction]) -> dict:
        """Format extractions as JSON."""
        raise NotImplementedError("TODO")

    async def format_as_excel(
        self, extractions: List[Extraction], template: OutputTemplate
    ) -> str:
        """Format extractions as Excel file.

        TODO: Use openpyxl / pandas, save to MinIO.
        """
        raise NotImplementedError("TODO")

    async def format_as_csv(
        self, extractions: List[Extraction], template: OutputTemplate
    ) -> str:
        """Format extractions as CSV file."""
        raise NotImplementedError("TODO")


output_service = OutputService()
