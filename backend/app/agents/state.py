"""
FILE: backend/app/agents/state.py
PURPOSE: Define the shared LangGraph AgentState TypedDict used by all nodes.

PRD SECTION REFERENCE: Section 9.1 - AgentState

WHAT TO BUILD:
- A TypedDict named AgentState that carries the complete extraction context across nodes.
- Use Annotated with an "append" reducer for list fields that accumulate (errors, logs).
- Use typing_extensions.NotRequired for optional terminal fields.

KEY REQUIREMENTS:
- All fields from PRD Section 9.1 must be present.
- state is immutable; nodes return partial dicts that LangGraph merges.
- Evidence framework: the evidence dict must map field_name -> {value, confidence, source_document, source_page, source_section, source_chunk_id, extraction_method}.
- NOT_FOUND policy: any field lacking evidence must be represented as "NOT_FOUND" in extracted/normalized/validated records.

DATA MODELS / SCHEMAS USED:
- AgentState fields (PRD 9.1):
  tenant_id: str
  job_id: str
  schema_id: str
  document_ids: List[str]
  configuration: dict          # Selected rules, mappings, output templates, RAG settings
  documents: List[dict]         # Parsed document data from ingestion pipeline
  classifications: List[dict]   # doc type classification per document
  structures: List[dict]        # Extracted sections/tables/refs per document
  knowledge: dict             # Resolved standards/clauses cross-references
  retrieved_chunks: List[dict] # Aggregated chunks from all RAG strategies
  extracted_records: List[dict] # Raw schema extraction output (list of records)
  ruled_records: List[dict]   # After rule execution
  normalized_records: List[dict] # After mapping normalization
  validated_records: List[dict] # After validation + flags
  self_rag_score: float
  needs_re_retrieval: bool
  final_output: dict
  evidence: dict                # Per-field evidence map
  errors: Annotated[list, "append"]
  logs: Annotated[list, "append"]

DEPENDENCIES (already in file):
- typing, typing_extensions, Annotated, TypedDict, NotRequired

ACCEPTANCE CRITERIA:
- [ ] AgentState matches PRD Section 9.1 exactly.
- [ ] errors and logs use an append reducer so partial returns accumulate.
- [ ] Optional fields use NotRequired.
- [ ] Type checker (mypy/pyright) passes on the definition.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph AgentState TypedDict definition."""

from typing import Annotated, Any, Optional, TypedDict

from typing_extensions import NotRequired


class AgentState(TypedDict):
    """Shared state passed between LangGraph nodes.

    Attributes:
        document_id: ID of the document being processed.
        tenant_id: Tenant scope.
        project_id: Project scope.
        schema_id: Target extraction schema ID.
        ocr_text: Raw OCR output text.
        layout: Layout analysis result.
        tables: Extracted tables.
        document_type: Detected document classification.
        entities: Extracted entities.
        retrieved_context: Context from RAG retrievers.
        extracted_data: Structured extraction result.
        validated_data: Data after validation.
        evidence: Evidence links.
        errors: List of processing errors.
        confidence: Overall confidence score.
        output: Final formatted output.
    """

    document_id: int
    tenant_id: int
    project_id: int
    schema_id: int
    ocr_text: str
    layout: dict
    tables: list
    document_type: str
    entities: list
    retrieved_context: list
    extracted_data: dict
    validated_data: dict
    evidence: list
    errors: Annotated[list, "append"]
    confidence: float
    output: NotRequired[Optional[dict]]
