"""
FILE: backend/app/extraction/ocr/paddle_ocr.py
PURPOSE: Fallback OCR provider using PaddleOCR for mixed-language and general documents.

PRD SECTION REFERENCE: Section 11.2 - OCR Layer (PaddleOCR fallback #2)

WHAT TO BUILD:
- Implement PaddleOCR class wrapping the paddleocr library.
- extract_text(image_path): returns plain text extracted from image.
- extract_boxes(image_path): returns list of [bounding_box, text, confidence] per detection.
- Lazy-load the engine on first call to avoid import overhead.
- Support GPU acceleration if configured.

KEY REQUIREMENTS:
- PaddleOCR is the SECOND fallback (after Gemini Vision).
- Must handle Chinese/English mixed documents well.
- Engine initialization should be lazy (_init_engine) and cached.
- Return empty string with error log on failure.
- Bounding boxes should be in a consistent format: [[x1,y1], [x2,y2], [x3,y3], [x4,y4]].

DATA MODELS / SCHEMAS USED:
- OCR output text; box format: [[x1,y1], [x2,y2], [x3,y3], [x4,y4]], text, confidence.

DEPENDENCIES (already in file):
- typing.Optional
- paddleocr (expected to be installed)

ACCEPTANCE CRITERIA:
- [ ] extract_text returns string from image path.
- [ ] extract_boxes returns list of [box, text, confidence].
- [ ] Engine is lazy-initialized once and reused.
- [ ] Handles paddleocr import/install errors gracefully.
- [ ] GPU flag is respected if available.

TODO: Replace all stub code below with full working implementation.
"""

"""PaddleOCR provider."""

from typing import Optional


class PaddleOCR:
    """OCR implementation using PaddleOCR.

    TODO: Integrate PaddleOCR engine.
    """

    def __init__(self, lang: str = "en", use_gpu: bool = False) -> None:
        """Initialize PaddleOCR.

        Args:
            lang: Language code.
            use_gpu: Whether to use GPU acceleration.
        """
        self.lang = lang
        self.use_gpu = use_gpu
        self._engine = None

    def _init_engine(self) -> None:
        """Lazy-init PaddleOCR engine.

        TODO: Import paddleocr and create engine instance.
        """
        raise NotImplementedError("TODO: initialize PaddleOCR engine")

    async def extract_text(self, image_path: str) -> str:
        """Extract text from an image.

        Args:
            image_path: Path to image file.

        Returns:
            Extracted text string.
        """
        raise NotImplementedError("TODO: implement Paddle OCR")

    async def extract_boxes(self, image_path: str) -> list:
        """Extract text with bounding boxes.

        Returns:
            List of detection results [box, text, confidence].
        """
        raise NotImplementedError("TODO: implement Paddle OCR with boxes")
