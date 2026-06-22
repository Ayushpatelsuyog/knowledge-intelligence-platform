# AI Knowledge Intelligence Platform (AKIP)

## Product Requirements Document (PRD) v1.0

---

# 1. Product Overview

## Vision

Build a multi-tenant SaaS platform that enables organizations to create domain-specific AI extraction systems without writing extraction code.

Organizations can:

* Build custom knowledge bases
* Upload standards, tenders, specifications, manuals, drawings, historical documents
* Define extraction schemas
* Define business rules
* Define mapping rules
* Define output formats
* Generate structured outputs from unstructured documents

The platform should support any industry:

* Electrical
* Mechanical
* Civil
* Oil & Gas
* Telecom
* EPC
* Manufacturing
* Healthcare
* Legal
* Construction

without requiring code changes.

---

# 2. Core Principle

The AI Engine is fixed.

The Business Logic is configurable.

No extraction logic should be hardcoded for a specific industry.

---

# 3. Product Goals

### Primary Goal

Convert unstructured documents into structured outputs using:

* Multi-Agent Systems
* Multi-RAG Architecture
* Knowledge Graphs
* Rule Engines
* Human Validation

### Accuracy Target

99.99%

Rule:

No Answer > Wrong Answer

System must never hallucinate.

If evidence is missing:

NOT_FOUND

must be returned.

---

# 4. Supported Inputs

## Documents

* PDF
* DOCX
* XLSX
* XLS
* TXT
* CSV
* Images

## Drawings

* PDF Drawings
* Scanned Drawings
* Engineering Drawings

## Scale

Maximum:

* 7 Documents per Job
* 1000 Pages per Job

Must remain horizontally scalable.

---

# 5. Multi-Tenant Architecture

## Tenant

Every organization is isolated.

Example:

Tenant A
Tenant B
Tenant C

Each tenant has:

* Users
* Projects
* Knowledge Bases
* Schemas
* Rules
* Outputs

No tenant can access another tenant's data.

---

# 6. User Roles

## Super Admin

Platform owner.

Can:

* Manage all tenants
* Monitor usage
* Manage subscriptions

---

## Tenant Admin

Can:

* Create projects
* Create knowledge bases
* Create schemas
* Create rules
* Approve indexing
* Manage users

---

## Reviewer

Can:

* Review AI outputs
* Approve results
* Reject results

---

## User

Can:

* Upload documents
* Run extraction
* Export outputs

---

# 7. Knowledge Base Module

## Purpose

Allow customers to create their own knowledge base.

### Supported Sources

* Standards
* Specifications
* Manuals
* SOPs
* Previous BOQs
* Tender Documents
* Internal Documents
* Catalogs
* Drawings

### Workflow

Upload
↓
Parse
↓
Index Preview
↓
Admin Approval
↓
Knowledge Base

No document enters production KB without approval.

---

# 8. Schema Builder

Purpose:

Allow customers to create custom extraction schemas.

Example:

CRM

Fields:

* Core
* SQMM
* Conductor

Another customer:

Pipe BOM

Fields:

* Pipe Size
* Schedule
* Material

No code changes required.

Schema must support:

* String
* Integer
* Float
* Boolean
* Enum
* Array

---

# 9. Rule Builder

Purpose:

Allow customers to create business logic.

Example:

IF Core = 1
AND CP = C

THEN

InnerSheath = ---

Rules must be configurable.

Rules must support:

* IF
* ELSE
* AND
* OR
* Comparisons
* Mathematical operators

Rules are versioned.

---

# 10. Mapping Builder

Purpose:

Normalize extracted values.

Example:

Galvanized Steel Wire Armour

↓

GI_Wire

Mappings are tenant-specific.

---

# 11. Output Builder

Supported Outputs:

* JSON
* Excel
* CSV
* REST API
* SAP Template
* ERP Template
* Custom Templates

Each tenant can create output templates.

---

# 12. Document Intelligence Engine

## Components

### OCR Layer

Gemini Vision

Fallback:

* PaddleOCR
* Tesseract

### Table Extraction

Priority:

1.
2. Camelot
3. PDFPlumber
4.

### Layout Analysis

Extract:

* Tables
* Clauses
* Headings
* References
* Images
* Drawings

---

# 13. Knowledge Storage Architecture

## MySQL

Stores:

* Tenants
* Users
* Projects
* Jobs
* Rules
* Schemas
* Outputs
* Audit Logs

---

## Qdrant

Stores:

* Embeddings
* Standards
* Clauses
* Tables
* Historical Outputs

Embedding Model:

embeddinggemma

---

## Neo4j

Stores:

Knowledge Graph

Example:

Standard
→ Part
→ Clause
→ Table
→ Property

---

# 14. Multi-RAG Architecture

## RAG 1

Vector Search

Qdrant

---

## RAG 2

Keyword Search

BM25

---

## RAG 3

Graph RAG

Neo4j

---

## RAG 4

Historical Retrieval

Previous Approved Outputs

---

## RAG 5

Multi-Hop Retrieval

Used for:

Reference Resolution

Example:

IS1554
→ Table 2
→ Thickness

---

# 15. Agent Architecture

Framework:

LangGraph

---

## Agent 1

Document Classification Agent

Classifies:

* Tender
* Datasheet
* Standard
* Drawing
* Specification

---

## Agent 2

Structure Extraction Agent

Extracts:

* Sections
* Tables
* References

---

## Agent 3

Knowledge Agent

Resolves:

* Standards
* Clauses
* References

---

## Agent 4

Retrieval Agent

Performs:

* Vector Search
* Graph Search
* BM25 Search

---

## Agent 5

Schema Extraction Agent

Extracts fields according to schema.

---

## Agent 6

Rule Execution Agent

Applies business rules.

---

## Agent 7

Normalization Agent

Maps values.

---

## Agent 8

Validation Agent

Checks:

* Missing values
* Rule conflicts
* KB conflicts

---

## Agent 9

Self-RAG Agent

Validates answer quality.

---

## Agent 10

Corrective-RAG Agent

Re-runs retrieval if confidence is low.

---

## Agent 11

Evidence Agent

Generates source references.

---

## Agent 12

Output Agent

Produces final output.

---

# 16. Human Approval Workflow

Documents
↓
AI Extraction
↓
Validation Screen
↓
Human Review
↓
Approve
↓
Final Output

Mandatory for enterprise mode.

---

# 17. Evidence Framework

Every field must store:

* Value
* Confidence
* Source Document
* Source Page
* Source Section

Example:

Armour

GI_Wire

Confidence:
99.2

Source:
MR.pdf

Page:
42

---

# 18. Data Storage Model

Store 3 layers.

Layer 1

Raw Extraction

Layer 2

Normalized Extraction

Layer 3

Approved Output

Never overwrite history.

---

# 19. Security

Authentication:

JWT

Authorization:

RBAC

Encryption:

AES-256

Passwords:

Argon2

Audit Logs:

Mandatory

---

# 20. Deployment

Phase 1:

SaaS

Docker + Kubernetes

---

Future:

On-Prem

Same codebase.

---

# 21. Technology Stack

Frontend

* Next.js
* TypeScript
* Tailwind
* ShadCN

Backend

* Python
* FastAPI

Agents

* LangGraph

LLM

* Gemma 4 31B

Vision

* Gemini

Embeddings

* embeddinggemma

Database

* MySQL

Vector DB

* Qdrant

Graph DB

* Neo4j

Cache

* Redis

Queue

* RabbitMQ

Storage

* MinIO

---

# 22. Success Metrics

Extraction Accuracy:
99.99%

Hallucination Rate:
<0.1%

Evidence Coverage:
100%

Approval Auditability:
100%

Multi-Tenant Isolation:
100%

Platform Availability:
99.9%





