"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/services/review_service.py
PURPOSE: Review business logic service for extraction approval workflow.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 7.2 (extractions table), 8.2 (Review Endpoints)

WHAT TO BUILD:
  - approve_extraction(db, payload) → Approve or reject an extraction result.
  - add_comment(db, payload) → Add a review comment or corrected data.
  - get_extraction_for_review(db, extraction_id) → Retrieve extraction with evidence for review UI.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Reviewer role can approve/reject and add comments.
  - Tenant Admin can also approve/reject.
  - 3-layer extraction storage: raw → normalized → approved.
  - On approval: copy normalized layer to approved layer, set status=approved, approved_by, approved_at, increment version.
  - On reject: set status=rejected, store review_comments.
  - add_comment appends to review_comments without overwriting existing comments.
  - corrected_data in payload updates the approved layer if provided.
  - Audit log every approve/reject/comment action with old_values/new_values.

DATA MODELS / SCHEMAS:
  - DB Model: Extraction (id, tenant_id, job_id, layer, record_index, data, evidence, confidence, status, approved_by, approved_at, review_comments, version).
  - Pydantic: ReviewAction, ReviewComment.

DEPENDENCIES ALREADY IN FILE:
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.models.Extraction
  - app.schemas.review

ACCEPTANCE CRITERIA:
  [ ] approve_extraction transitions extraction to approved layer with immutable version.
  [ ] reject_extraction sets status=rejected and stores reason.
  [ ] add_comment appends to review_comments list.
  [ ] get_extraction_for_review returns full evidence map per field.
  [ ] corrected_data updates approved layer values when provided.
  [ ] All methods use async SQLAlchemy queries.

TODO: Replace all stub code below with full working implementation.
"""

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Extraction
from app.schemas.review import ReviewAction, ReviewComment


class ReviewService:
    """Service for extraction review and approval workflow."""

    async def approve_extraction(
        self, db: AsyncSession, payload: ReviewAction
    ) -> Extraction:
        """Approve or reject an extraction result.

        TODO: Update status, log review metadata.
        """
        raise NotImplementedError("TODO")

    async def add_comment(
        self, db: AsyncSession, payload: ReviewComment
    ) -> Extraction:
        """Add a review comment or corrected data.

        TODO: Append comment, optionally update corrected data.
        """
        raise NotImplementedError("TODO")

    async def get_extraction_for_review(
        self, db: AsyncSession, extraction_id: int
    ) -> Extraction:
        """Retrieve extraction with evidence for review UI.

        TODO: Load extraction and evidence.
        """
        raise NotImplementedError("TODO")


review_service = ReviewService()
