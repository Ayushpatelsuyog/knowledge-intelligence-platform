"""
FILE: backend/app/storage/file_manager.py
PURPOSE: Utility for managing temporary files, generating structured storage paths, and validating uploads.

PRD SECTION REFERENCE: Section 11.1 - Ingestion Pipeline; Section 5.1 - Tenant Isolation Model

WHAT TO BUILD:
- Implement FileManager class that:
  1. generate_path(tenant_id, document_id, filename): returns MinIO-compatible path.
  2. save_temp(data, suffix): writes bytes to a secure temp file and returns path.
  3. cleanup_temp(path): deletes the temp file.
  4. validate_extension(filename, allowed): checks file extension against allowed list.
  5. validate_size(data, max_bytes): checks file size against max limit.
  6. get_mime_type(filename): infers MIME type from extension.

KEY REQUIREMENTS:
- Path format: tenant-{tenant_id}/documents/{kb_id}/{doc_id}/{filename} (or simplified tenant/{tenant_id}/documents/{document_id}/{filename} for generic use).
- Temp files must be created in a secure directory (tempfile.mkstemp).
- Allowed extensions: pdf, png, jpg, jpeg, tiff, bmp, gif, docx, xlsx, csv, txt.
- Cleanup must be safe (check existence before remove).
- Tenant isolation must be enforced in path generation.

DATA MODELS / SCHEMAS USED:
- Document model (PRD 7.3): id, tenant_id, knowledge_base_id, file_name.

DEPENDENCIES (already in file):
- os, tempfile, pathlib.Path, typing.Optional

ACCEPTANCE CRITERIA:
- [ ] generate_path returns correct tenant-scoped path.
- [ ] save_temp creates a secure temp file and returns its path.
- [ ] cleanup_temp safely removes the temp file.
- [ ] validate_extension returns True for allowed extensions.
- [ ] validate_size returns True for files under max_bytes.
- [ ] get_mime_type returns correct MIME type for common extensions.

TODO: Replace all stub code below with full working implementation.
"""

"""File management utilities (temp files, path generation)."""

import os
import tempfile
from pathlib import Path
from typing import Optional


class FileManager:
    """Utility for managing uploaded and temporary files.

    TODO: Implement cleanup, path generation, validation.
    """

    def __init__(self, base_dir: Optional[str] = None) -> None:
        """Initialize file manager.

        Args:
            base_dir: Base directory for temp storage.
        """
        self.base_dir = base_dir or tempfile.gettempdir()

    def generate_path(self, tenant_id: int, document_id: int, filename: str) -> str:
        """Generate a structured storage path.

        Args:
            tenant_id: Tenant ID.
            document_id: Document ID.
            filename: Original filename.

        Returns:
            Structured path string.
        """
        return f"tenant/{tenant_id}/documents/{document_id}/{filename}"

    def save_temp(self, data: bytes, suffix: str = ".tmp") -> str:
        """Save bytes to a temporary file.

        Args:
            data: File bytes.
            suffix: File suffix.

        Returns:
            Temporary file path.
        """
        fd, path = tempfile.mkstemp(suffix=suffix, dir=self.base_dir)
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        return path

    def cleanup_temp(self, path: str) -> None:
        """Delete a temporary file.

        Args:
            path: File path to delete.
        """
        if os.path.exists(path):
            os.remove(path)

    def validate_extension(self, filename: str, allowed: list) -> bool:
        """Validate file extension against allowed list.

        Args:
            filename: Uploaded filename.
            allowed: List of allowed extensions.

        Returns:
            True if extension is allowed.
        """
        ext = Path(filename).suffix.lower()
        return ext in allowed


file_manager = FileManager()
