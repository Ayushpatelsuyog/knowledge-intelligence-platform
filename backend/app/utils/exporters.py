"""
FILE: backend/app/utils/exporters.py
PURPOSE: Export utilities for generating JSON, Excel, and CSV output files.

PRD SECTION REFERENCE: Section 7.3 - Output Templates; Section 8.2 - Core CRUD Endpoints (Outputs)

WHAT TO BUILD:
- export_to_json(data): returns UTF-8 JSON bytes with indentation.
- export_to_csv(data): returns UTF-8 CSV bytes with header row.
- export_to_excel(data, sheet_name): returns Excel (.xlsx) bytes using openpyxl via pandas.
- export_to_template(data, template_config): applies a custom template mapping (column rename, formatting rules).
- export_to_api_payload(data, template_config): formats records into a REST API payload dict.

KEY REQUIREMENTS:
- All exports must preserve evidence metadata (do not strip evidence when included in data).
- JSON export must be valid UTF-8 with ensure_ascii=False.
- CSV export must use utf-8-sig encoding for Excel compatibility.
- Excel export must handle large datasets efficiently (use pandas ExcelWriter with openpyxl).
- NOT_FOUND values must be preserved in all formats.
- Template config mapping (PRD 7.3): column rename, date formats, numeric precision.
- Handle empty data gracefully (return valid empty file bytes, not crash).

DATA MODELS / SCHEMAS USED:
- Output template schema (PRD 7.3): format, template_config, file_template.
- Record schema: dict of field_name -> value (may include nested evidence dicts).

DEPENDENCIES (already in file):
- csv, json, io.BytesIO, io.StringIO, typing.Any, typing.List
- pandas, openpyxl

ACCEPTANCE CRITERIA:
- [ ] export_to_json returns valid UTF-8 JSON bytes.
- [ ] export_to_csv returns UTF-8 CSV bytes with correct headers.
- [ ] export_to_excel returns valid .xlsx bytes.
- [ ] export_to_template applies column mappings and formatting rules.
- [ ] export_to_api_payload returns a JSON-ready dict.
- [ ] Empty data produces valid empty files (not crash).
- [ ] NOT_FOUND values are preserved.

TODO: Replace all stub code below with full working implementation.
"""

"""Export utilities for JSON, Excel, CSV."""

import csv
import json
from io import BytesIO, StringIO
from typing import Any, List

import pandas as pd
from openpyxl import Workbook


def export_to_json(data: List[dict]) -> bytes:
    """Export data as JSON bytes.

    Args:
        data: List of dictionaries.

    Returns:
        JSON-encoded bytes.
    """
    return json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")


def export_to_csv(data: List[dict]) -> bytes:
    """Export data as CSV bytes.

    Args:
        data: List of dictionaries.

    Returns:
        CSV-encoded bytes.
    """
    if not data:
        return b""
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    return output.getvalue().encode("utf-8")


def export_to_excel(data: List[dict], sheet_name: str = "Data") -> bytes:
    """Export data as Excel bytes.

    Args:
        data: List of dictionaries.
        sheet_name: Target sheet name.

    Returns:
        Excel file bytes.
    """
    df = pd.DataFrame(data)
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name=sheet_name, index=False)
    return buffer.getvalue()
