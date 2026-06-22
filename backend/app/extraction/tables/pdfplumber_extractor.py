"""
FILE: backend/app/extraction/tables/pdfplumber_extractor.py
PURPOSE: Fallback PDF table and text extraction using pdfplumber.

PRD SECTION REFERENCE: Section 11.3 - Table Extraction (PDFPlumber fallback #2)

WHAT TO BUILD:
- Implement PDFPlumberExtractor that uses pdfplumber to extract tables and text+bbox from PDFs.
- extract_tables(pdf_path, pages): returns list of table dicts.
- extract_text_with_bbox(pdf_path): returns text elements with bounding boxes per page.
- Handle pages parameter as optional list of page indices.

KEY REQUIREMENTS:
- PDFPlumber is the SECOND fallback (after Camelot).
- Must handle scanned/complex tables better than Camelot in some cases.
- Table output format should match CamelotExtractor for pipeline consistency:
  {page: int, order: int, data: List[List[str]], bbox: Optional[list]}.
- extract_text_with_bbox is used for layout analysis and evidence bounding boxes.
- Handle pdfplumber import errors gracefully.

DATA MODELS / SCHEMAS USED:
- Table schema: {page: int, order: int, data: List[List[str]], bbox: Optional[list]}.
- Text+bbox schema per page: {page_number: int, elements: [{text, x0, y0, x1, y1, fontname, size}]}.

DEPENDENCIES (already in file):
- pdfplumber (expected to be installed)

ACCEPTANCE CRITERIA:
- [ ] extract_tables returns list of table dicts.
- [ ] extract_text_with_bbox returns list of page dicts with text elements.
- [ ] Pages parameter filters correctly.
- [ ] Handles pdfplumber failures gracefully (return []).
- [ ] Output format is compatible with CamelotExtractor for downstream merging.

TODO: Replace all stub code below with full working implementation.
"""

"""Table extraction using pdfplumber."""


class PDFPlumberExtractor:
    """PDF table extraction using pdfplumber.

    TODO: Integrate pdfplumber.
    """

    def __init__(self) -> None:
        """Initialize pdfplumber extractor."""
        pass

    async def extract_tables(self, pdf_path: str, pages: list = None) -> list:
        """Extract tables from a PDF.

        Args:
            pdf_path: Path to PDF file.
            pages: Optional list of page indices.

        Returns:
            List of extracted tables.
        """
        raise NotImplementedError("TODO: implement pdfplumber table extraction")

    async def extract_text_with_bbox(self, pdf_path: str) -> list:
        """Extract text with bounding boxes per page.

        Returns:
            List of page dictionaries with text elements.
        """
        raise NotImplementedError("TODO: implement pdfplumber text+bbox extraction")
