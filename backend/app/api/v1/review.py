"""
VIBE-CODING PROMPT — Replace all stub code below with full working implementation.

FILE: backend/app/api/v1/review.py
PURPOSE: Review API routes for human-in-the-loop validation of extraction results.
PRD SECTIONS: 5.1 (Tenant Isolation), 5.2 (RBAC), 5.3 (Permission Matrix), 6.1, 7.2 (extractions table), 8.2

WHAT TO BUILD:
  - POST /api/v1/review/approve  → Approve or reject an extraction result.
  - POST /api/v1/review/comment → Add a review comment or corrected data.

KEY REQUIREMENTS:
  - tenant_id from auth context; enforce isolation.
  - Reviewer role can approve/reject and add comments.
  - Tenant Admin can also approve/reject.
  - User role can view own extractions but not approve (unless in enterprise_review mode and assigned).
  - On approval: copy normalized layer to approved layer, set status=approved, approved_by, approved_at.
  - On reject: set status=rejected, store review_comments.
  - 3-layer extraction storage: raw → normalized → approved (immutable versions).
  - Audit log every approve/reject/comment action.

DATA MODELS / SCHEMAS:
  - DB Model: Extraction (id, tenant_id, job_id, layer, record_index, data, evidence, confidence, status, approved_by, approved_at, review_comments, version).
  - Pydantic: ReviewAction (extraction_id, decision, corrected_data, comments), ReviewComment (extraction_id, comment, corrected_data).

DEPENDENCIES ALREADY IN FILE:
  - fastapi (APIRouter, Depends, HTTPException, status)
  - sqlalchemy.ext.asyncio.AsyncSession
  - app.db.session.get_db
  - app.schemas.output, app.schemas.review

ACCEPTANCE CRITERIA:
  [ ] Approve transitions extraction to approved layer with immutable version.
  [ ] Reject sets status=rejected and stores reason.
  [ ] Comments append to review_comments without overwriting.
  [ ] corrected_data in payload updates the approved layer if provided.
  [ ] RBAC enforced: only Reviewer and Tenant Admin can mutate.
  [ ] Audit log captures old_values, new_values, user_id, timestamp.

TODO: Replace all stub code below with full working implementation.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.output import ExtractionOut
from app.schemas.review import ReviewAction, ReviewComment

router = APIRouter()


@router.post("/approve", response_model=ExtractionOut)
async def approve_extraction(
    payload: ReviewAction,
    db: AsyncSession = Depends(get_db),
) -> ExtractionOut:
    """Approve or reject an extraction result.

    Args:
        payload: Review action with approval decision.
        db: Database session.

    Returns:
        Updated extraction result.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement extraction approval",
    )


@router.post("/comment", response_model=ExtractionOut)
async def comment_extraction(
    payload: ReviewComment,
    db: AsyncSession = Depends(get_db),
) -> ExtractionOut:
    """Add a review comment or corrected data to an extraction.

    Args:
        payload: Review comment payload.
        db: Database session.

    Returns:
        Updated extraction result.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="TODO: implement extraction comment",
    )
