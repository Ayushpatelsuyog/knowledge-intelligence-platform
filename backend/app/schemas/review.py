"""
FILE: backend/app/schemas/review.py
PURPOSE: Human-in-the-loop review request/response Pydantic schemas for AKIP extraction validation.
PRD SECTION: Section 8.2 (Extractions/Review Endpoints), Section 12.2 (Review Panel)

WHAT TO BUILD:
- `ReviewAction`: extraction_id, approved (bool), comment (optional).
- `ReviewComment`: extraction_id, comment, corrected_data (optional dict of user overrides).
- `ReviewBatchAction`: list of extraction_ids + approved + comment for bulk approve/reject.
- `ReviewOut`: extraction record with Evidence popover data, confidence badges, inline edit support.

KEY REQUIREMENTS:
- Reviewer role can read all outputs and update (approve/reject) extraction records.
- Enterprise review mode requires human approval before final output generation.
- Comments and corrected_data are stored immutably with version history.
- Approve/reject per record or per job.
- Evidence must be viewable per cell (source document, page, section, chunk text).

DATA MODELS / SCHEMAS:
- ReviewAction, ReviewComment, ReviewBatchAction, ReviewOut

DEPENDENCIES: datetime, typing, pydantic (BaseModel, Field)

ACCEPTANCE CRITERIA:
- [ ] ReviewAction validates extraction_id and approved boolean.
- [ ] ReviewComment validates extraction_id and comment text.
- [ ] ReviewBatchAction accepts list of extraction_ids.
- [ ] Reviewer role enforcement checked at API layer.
- [ ] Corrected data accepted as optional JSON dict.

TODO: Replace all stub code below with full working implementation.
"""

"""Review Pydantic schemas."""

from typing import Optional

from pydantic import BaseModel, Field


class ReviewAction(BaseModel):
    """Schema for approving or rejecting an extraction."""

    extraction_id: int = Field(..., description="Extraction result ID")
    approved: bool = Field(..., description="Approval decision")
    comment: Optional[str] = Field(None, description="Review comment")


class ReviewComment(BaseModel):
    """Schema for adding a review comment."""

    extraction_id: int = Field(..., description="Extraction result ID")
    comment: str = Field(..., description="Comment text")
    corrected_data: Optional[dict] = Field(None, description="User-corrected data")
