"""
FILE: backend/app/extraction/ocr/tesseract_ocr.py
PURPOSE: Final fallback OCR provider using Tesseract for simple text PDFs.

PRD SECTION REFERENCE: Section 11.2 - OCR Layer (Tesseract fallback #3)

WHAT TO BUILD:
- Implement TesseractOCR class wrapping pytesseract.
- extract_text(image_path): returns plain text from image or PDF page image.
- extract_boxes(image_path): returns word/line boxes with coordinates.
- Allow custom tesseract executable path via constructor or env var.

KEY REQUIREMENTS:
- Tesseract is the LAST fallback (after Gemini Vision and PaddleOCR).
- Best suited for simple, clean text PDFs / images.
- Must handle pytesseract import errors gracefully.
- Return empty string with error log on failure.
- Boxes should include left, top, width, height, text, and confidence.

DATA MODELS / SCHEMAS USED:
- OCR output text; box format: {left, top, width, height, text, confidence}.

DEPENDENCIES (already in file):
- typing.Optional
- pytesseract (expected to be installed)

ACCEPTANCE CRITERIA:
- [ ] extract_text returns string from image path.
- [ ] extract_boxes returns list of word/line dicts with coordinates.
- [ ] Custom tesseract_cmd path is respected.
- [ ] Handles missing pytesseract or tesseract binary gracefully.

TODO: Replace all stub code below with full working implementation.
"""

"""Tesseract OCR provider."""

from typing import Optional


class TesseractOCR:
    """OCR implementation using Tesseract.

    TODO: Integrate pytesseract.
    """

    def __init__(self, tesseract_cmd: Optional[str] = None) -> None:
        """Initialize Tesseract OCR.

        Args:
            tesseract_cmd: Path to tesseract executable.
        """
        self.tesseract_cmd = tesseract_cmd

    async def extract_text(self, image_path: str) -> str:
        """Extract text from an image.

        Args:
            image_path: Path to image file.

        Returns:
            Extracted text string.
        """
        raise NotImplementedError("TODO: implement Tesseract OCR")

    async def extract_boxes(self, image_path: str) -> list:
        """Extract text with bounding boxes.

        Returns:
            List of word/line boxes with coordinates.
        """
        raise NotImplementedError("TODO: implement Tesseract OCR with boxes")
