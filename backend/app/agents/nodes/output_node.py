"""
FILE: backend/app/agents/nodes/output_node.py
PURPOSE: LangGraph terminal node that formats final extraction results into the configured output template.

PRD SECTION REFERENCE: Section 9.3 - Agent #12: Output Agent; Section 7.3 - Output Templates

WHAT TO BUILD:
- Load the selected output template(s) from state["configuration"]["output_template_ids"].
- Assemble final output dict containing:
  - records: state["validated_records"]
  - evidence: state["evidence"]
  - confidence: overall job confidence (average of per-record confidence)
  - errors: state["errors"]
  - logs: state["logs"]
  - job_metadata: {job_id, tenant_id, schema_id, document_ids, mode}
- If template format is json / excel / csv / rest_api / sap_template / erp_template / custom,
  apply the template_config mapping to transform field names and apply formatting rules.
- Store the final output in state["final_output"].

KEY REQUIREMENTS:
- Output populates state["final_output"] and state["output"].
- Must support multiple output templates in a single run (return a dict of format -> bytes/payload).
- For REST/API templates, the payload should be a JSON dict ready for HTTP POST.
- Evidence must be preserved in all output formats (human review depends on it).
- NOT_FOUND values must be explicitly preserved (not silently dropped).

DATA MODELS / SCHEMAS USED:
- AgentState fields: validated_records, evidence, errors, logs, configuration, final_output, output, tenant_id, job_id, schema_id, document_ids.
- Output template schema (PRD 7.3): format, template_config, file_template.

DEPENDENCIES (already in file):
- app.agents.state.AgentState
- app.utils.exporters (expected for excel/csv generation)

ACCEPTANCE CRITERIA:
- [ ] Returns dict update with "final_output" and "output".
- [ ] final_output contains records, evidence, confidence, errors, logs, job_metadata.
- [ ] Overall confidence is computed as average per-record confidence.
- [ ] NOT_FOUND values are preserved, not filtered out.
- [ ] Template formatting rules (column mapping, date formats) are applied correctly.
- [ ] Logs completion of output generation.

TODO: Replace all stub code below with full working implementation.
"""

"""LangGraph node: Final output formatting."""

from app.agents.state import AgentState


def output_node(state: AgentState) -> dict:
    """Format final extraction result into output structure.

    Args:
        state: Current agent state.

    Returns:
        State update with output dict.
    """
    # TODO: Assemble final output with data, evidence, confidence, errors
    return {
        "output": {
            "data": state.get("validated_data", {}),
            "evidence": state.get("evidence", []),
            "confidence": state.get("confidence", 0.0),
            "errors": state.get("errors", []),
        }
    }
