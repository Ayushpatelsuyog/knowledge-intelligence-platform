"""
FILE: backend/app/extraction/tables/camelot_extractor.py
PURPOSE: Primary PDF table extraction using Camelot.

PRD SECTION REFERENCE: Section 11.3 - Table Extraction (Camelot primary)

WHAT TO BUILD:
- Implement CamelotExtractor that uses camelot-py to read tables from PDFs.
- extract_tables(pdf_path, pages): returns list of extracted tables as dicts.
- extract_to_dataframes(pdf_path, pages): returns list of pandas DataFrames.
- Support both "lattice" and "stream" flavors; default to "lattice".
- Parse each table into a structured dict: {page, order, data: [[cell, ...], ...], accuracy}.

KEY REQUIREMENTS:
- Camelot is the PRIMARY table extractor.
- Must handle pages parameter ("all", "1,3-5", etc.).
- If Camelot returns no tables, return empty list so the pipeline falls back to PDFPlumber.
- Each table must include page number, bounding box (if available), and cell-level text.
- Handle camelot import errors gracefully (log error, return empty list).

DATA MODELS / SCHEMAS USED:
- Table schema: {page: int, order: int, data: List[List[str]], accuracy: float, bbox: Optional[list]}.

DEPENDENCIES (already in file):
- camelot-py (expected to be installed)
- pandas (expected for DataFrames)

ACCEPTANCE CRITERIA:
- [ ] extract_tables returns a list of table dicts from a PDF.
- [ ] extract_to_dataframes returns a list of pandas DataFrames.
- [ ] Pages parameter supports "all", comma-separated, and range syntax.
- [ ] Handles Camelot failures gracefully (return []).
- [ ] Table cells preserve multi-line text.

TODO: Replace all stub code below with full working implementation.
"""

"""Table extraction using Camelot."""


class CamelotExtractor:
    """PDF table extraction using Camelot.

    TODO: Integrate camelot-py.
    """

    def __init__(self, flavor: str = "lattice") -> None:
        """Initialize Camelot extractor.

        Args:
            flavor: Extraction flavor (lattice or stream).
        """
        self.flavor = flavor

    async def extract_tables(self, pdf_path: str, pages: str = "all") -> list:
        """Extract tables from a PDF.

        Args:
            pdf_path: Path to PDF file.
            pages: Page range string (e.g., '1,3-5' or 'all').

        Returns:
            List of extracted tables as DataFrames/dicts.
        """
        raise NotImplementedError("TODO: implement Camelot table extraction")

    async def extract_to_dataframes(self, pdf_path: str, pages: str = "all") -> list:
        """Extract tables as pandas DataFrames.

        Returns:
            List of pandas DataFrames.
        """
        raise NotImplementedError("TODO: implement Camelot to DataFrames")
