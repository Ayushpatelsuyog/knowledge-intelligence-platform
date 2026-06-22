"""
FILE: backend/app/extraction/ocr/gemini_ocr.py
PURPOSE: Primary OCR provider using Google Gemini Vision for complex drawings and scanned PDFs.

PRD SECTION REFERENCE: Section 11.2 - OCR Layer (Gemini Vision primary)

WHAT TO BUILD:
- Implement GeminiOCR class that calls the Gemini multimodal API.
- extract_text(image_path): sends image to Gemini and returns plain text.
- extract_structured(image_path, prompt): sends image + structured prompt and returns a JSON dict.
- Support batch processing for multi-page documents.
- Handle API rate limits, retries, and timeouts.

KEY REQUIREMENTS:
- Gemini is the PRIMARY OCR engine; it must handle technical drawings, scanned PDFs, and handwriting.
- All requests must include tenant context in metadata where possible (for audit logging).
- API key is read from settings or constructor argument.
- Return empty string with error log on failure (do not crash pipeline).
- NOT_FOUND policy: if OCR returns no readable text, return "" so downstream nodes handle it.

DATA MODELS / SCHEMAS USED:
- Document model metadata: id, tenant_id, file_name, page_count.
- OCR output: plain text or structured JSON.

DEPENDENCIES (already in file):
- typing.Optional
- Google Generative AI SDK (genai) expected to be installed.

ACCEPTANCE CRITERIA:
- [ ] extract_text returns a string for a given image path.
- [ ] extract_structured returns a dict for a given image path and prompt.
- [ ] Handles API errors gracefully (empty string, logged exception).
- [ ] Retries on transient failures (up to 3 retries with exponential backoff).
- [ ] Batch mode processes multiple pages efficiently.

TODO: Replace all stub code below with full working implementation.
"""

"""Gemini-powered OCR provider."""

from typing import Optional


class GeminiOCR:
    """OCR implementation using Google's Gemini multimodal API.

    TODO: Implement image-to-text extraction via Gemini API.
    """

    def __init__(self, api_key: Optional[str] = None) -> None:
        """Initialize Gemini OCR client.

        Args:
            api_key: Gemini API key.
        """
        self.api_key = api_key

    async def extract_text(self, image_path: str) -> str:
        """Extract text from an image using Gemini.

        Args:
            image_path: Path to image file.

        Returns:
            Extracted text string.
        """
        raise NotImplementedError("TODO: implement Gemini OCR")

    async def extract_structured(self, image_path: str, prompt: str) -> dict:
        """Extract structured data from an image using Gemini.

        Args:
            image_path: Path to image file.
            prompt: Instruction prompt for Gemini.

        Returns:
            Structured data dictionary.
        """
        raise NotImplementedError("TODO: implement Gemini structured extraction")
