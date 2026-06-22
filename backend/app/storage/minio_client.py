"""
FILE: backend/app/storage/minio_client.py
PURPOSE: Async-friendly MinIO client wrapper for document uploads, downloads, and presigned URLs.

PRD SECTION REFERENCE: Section 4.2 - Technology Stack (MinIO); Section 5.1 - Tenant Isolation Model

WHAT TO BUILD:
- Implement MinioClient class that:
  1. Connects to MinIO using settings.MINIO_ENDPOINT, MINIO_ACCESS_KEY, MINIO_SECRET_KEY, MINIO_SECURE.
  2. Ensures the default bucket exists on init (or creates it).
  3. upload_file(object_name, data, length, content_type): uploads bytes to MinIO.
  4. download_file(object_name): downloads object bytes.
  5. delete_file(object_name): removes an object.
  6. get_presigned_url(object_name, expiry): generates a temporary access URL.
  7. list_objects(prefix): lists objects under a tenant prefix.

KEY REQUIREMENTS:
- Bucket structure must follow tenant-{tenant_id}/documents/{kb_id}/{doc_id}/{filename}.
- All operations must enforce tenant isolation via object name prefixes.
- upload_file must validate content type and size (max per-tenant quota if applicable).
- download_file must return raw bytes.
- get_presigned_url expiry defaults to 3600 seconds.
- Handle MinIO connection errors gracefully (log and raise appropriate exception).

DATA MODELS / SCHEMAS USED:
- MinIO bucket path: tenant-{tenant_id}/documents/{kb_id}/{doc_id}/{filename}
- Document model (PRD 7.3): id, tenant_id, knowledge_base_id, file_name, file_path (MinIO object name).

DEPENDENCIES (already in file):
- minio.Minio
- app.config.settings

ACCEPTANCE CRITERIA:
- [ ] upload_file stores object and returns the object name/path.
- [ ] download_file returns bytes for existing object; raises for missing object.
- [ ] delete_file removes object.
- [ ] get_presigned_url returns a valid temporary URL.
- [ ] list_objects respects prefix (tenant isolation).
- [ ] _ensure_bucket creates bucket if it does not exist.
- [ ] Handles MinIO errors gracefully.

TODO: Replace all stub code below with full working implementation.
"""

"""MinIO object storage client."""

from typing import BinaryIO, Optional

from minio import Minio

from app.config import settings


class MinioClient:
    """Async-friendly MinIO client wrapper.

    TODO: Add async upload/download wrappers.
    """

    def __init__(self) -> None:
        """Initialize MinIO client."""
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE,
        )
        self.bucket = settings.MINIO_BUCKET
        self._ensure_bucket()

    def _ensure_bucket(self) -> None:
        """Ensure the default bucket exists.

        TODO: Check and create bucket if missing.
        """
        pass

    async def upload_file(
        self,
        object_name: str,
        data: BinaryIO,
        length: int,
        content_type: str = "application/octet-stream",
    ) -> str:
        """Upload a file to MinIO.

        Args:
            object_name: Target object path in bucket.
            data: File-like object.
            length: Content length.
            content_type: MIME type.

        Returns:
            Object name/path.
        """
        raise NotImplementedError("TODO: implement MinIO upload")

    async def download_file(self, object_name: str) -> bytes:
        """Download a file from MinIO.

        Args:
            object_name: Object path in bucket.

        Returns:
            File bytes.
        """
        raise NotImplementedError("TODO: implement MinIO download")

    async def delete_file(self, object_name: str) -> None:
        """Delete an object from MinIO.

        Args:
            object_name: Object path in bucket.
        """
        raise NotImplementedError("TODO: implement MinIO delete")

    async def get_presigned_url(self, object_name: str, expiry: int = 3600) -> str:
        """Generate a presigned URL for an object.

        Args:
            object_name: Object path in bucket.
            expiry: URL expiration in seconds.

        Returns:
            Presigned URL string.
        """
        raise NotImplementedError("TODO: implement presigned URL")


minio_client = MinioClient()
