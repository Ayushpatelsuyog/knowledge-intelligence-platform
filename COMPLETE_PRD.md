# AI Knowledge Intelligence Platform (AKIP)
## Complete Implementation-Ready PRD v2.0

**Document Type:** Technical Product Requirements Document for Vibe Coding  
**Target Audience:** AI Coding Assistants / Vibe Coders / Implementation Teams  
**Platform:** Multi-tenant SaaS (SaaS first, On-Prem later)  
**Primary Language:** Python (Backend) + TypeScript/Next.js (Frontend)  
**Status:** Implementation Blueprint

---

## 1. Document Purpose

This PRD transforms the high-level AKIP concept into a complete, structured, implementation-ready specification. It is designed to be fed directly into "vibe coding" tools and AI coding assistants to generate working code, database schemas, APIs, and frontend components without ambiguity.

### How to Use This Document

1. **Section 2-5**: Understand the product context and constraints.
2. **Section 6-11**: Build the backend (Python/FastAPI, databases, agents).
3. **Section 12**: Build the frontend (Next.js + Tailwind + ShadCN).
4. **Section 13-15**: Deploy, secure, and test.
5. **Section 16**: Use the checklist as acceptance criteria.

---

## 2. Executive Summary

AKIP is a **multi-tenant SaaS platform** that lets organizations build **domain-specific AI extraction systems** without writing extraction code. The core principle is:

> **AI Engine is fixed. Business Logic is configurable.**

Organizations upload unstructured documents (PDFs, drawings, specs, tenders) and configure schemas, rules, mappings, and output templates. The platform extracts structured data using a multi-agent, multi-RAG, knowledge-graph architecture with mandatory evidence tracking and optional human approval.

### North Star Metrics

| Metric | Target | Enforcement |
|--------|--------|-------------|
| Extraction Accuracy | 99.99% | Self-RAG + Corrective-RAG + Human Review |
| Hallucination Rate | <0.1% | Evidence Framework + NOT_FOUND policy |
| Evidence Coverage | 100% | Every field must have source reference |
| Approval Auditability | 100% | All approvals logged, immutable history |
| Multi-Tenant Isolation | 100% | Row-level tenant isolation + RBAC |
| Platform Availability | 99.9% | Horizontal scaling + load balancing |

### Golden Rule

> **No Answer > Wrong Answer.** If evidence is missing, the system must return `NOT_FOUND`, never hallucinate.

---

## 3. Product Vision & Scope

### 3.1 Vision Statement

Build the most reliable AI extraction platform for technical and regulated industries, where every extracted value is traceable, explainable, and auditable.

### 3.2 In Scope

- Multi-tenant SaaS platform with RBAC
- Knowledge base creation with admin approval workflow
- Visual schema builder (no-code)
- Visual rule builder (no-code)
- Mapping / normalization builder
- Output template builder (JSON, Excel, CSV, REST, SAP/ERP templates)
- Document ingestion and OCR pipeline
- Multi-agent extraction pipeline (LangGraph)
- Multi-RAG retrieval architecture
- Knowledge graph storage (Neo4j)
- Human-in-the-loop validation workflow
- Evidence framework (value, confidence, source)
- Audit logging and version history
- Export and API delivery

### 3.3 Out of Scope (Phase 1)

- On-premise deployment (same codebase, but deployment out of phase 1)
- Real-time collaborative editing
- Mobile native apps
- Custom LLM training
- Automatic schema generation from documents

### 3.4 Supported Industries (No Code Changes Required)

Electrical, Mechanical, Civil, Oil & Gas, Telecom, EPC, Manufacturing, Healthcare, Legal, Construction.

---

## 4. Core Architecture Overview

### 4.1 High-Level Flow

```
Tenant Admin creates:
  ├── Knowledge Base (upload + approve documents)
  ├── Schema (fields, types, validation)
  ├── Rules (IF/THEN business logic)
  ├── Mappings (value normalization)
  └── Output Templates (JSON/Excel/CSV/API/SAP/ERP)

User uploads Job documents (max 7 docs, max 1000 pages)
  ↓
Document Intelligence Engine (OCR + Layout + Table extraction)
  ↓
LangGraph Multi-Agent Pipeline
  ↓
Multi-RAG Retrieval (Vector + BM25 + Graph + Historical + Multi-Hop)
  ↓
Schema Extraction + Rule Execution + Normalization + Validation
  ↓
Evidence Framework attaches source + confidence to every field
  ↓
Human Review Screen (optional/mandatory for enterprise)
  ↓
Approved Output → JSON / Excel / CSV / API / SAP / ERP
```

### 4.2 Technology Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Frontend | Next.js 14 (App Router), TypeScript, Tailwind CSS, ShadCN UI | Web application UI |
| Backend API | Python 3.11+, FastAPI | REST API, async job orchestration |
| Agent Framework | LangGraph | Multi-agent workflow orchestration |
| LLM | Gemma 4 31B (or configured via env) | Reasoning, extraction, validation |
| Vision OCR | Gemini Vision (primary), PaddleOCR (fallback), Tesseract (fallback) | Image/drawing OCR |
| Table Extraction | Camelot (primary), PDFPlumber (fallback) | Table parsing from PDFs |
| Embeddings | embeddinggemma | Vector embeddings |
| Vector DB | Qdrant | Semantic search, chunk storage |
| Graph DB | Neo4j | Knowledge graph relationships |
| Relational DB | MySQL 8 | Tenants, users, jobs, schemas, rules, audit logs |
| Cache | Redis | Session, job state, rate limiting |
| Queue | RabbitMQ | Background job processing |
| Object Storage | MinIO | Document files, exports, templates |
| Auth | JWT (access + refresh tokens) + RBAC | Authentication and authorization |
| Encryption | AES-256 (data at rest), TLS 1.3 (data in transit) | Security |
| Passwords | Argon2id | Password hashing |
| Deployment | Docker / Kubernetes (optional), native services | Scalable SaaS deployment |

---

## 5. Multi-Tenant Model & RBAC

### 5.1 Tenant Isolation Model

Every organization is a **Tenant**. All data is isolated at the tenant level. No cross-tenant reads are allowed.

- Tenant ID must be present in **every** database table, API request, vector metadata, and graph node property.
- API endpoints must enforce `tenant_id` from the authenticated user's context, never from request body.
- Row-level security in MySQL is enforced via `tenant_id` column + application-layer filtering.
- Qdrant uses tenant-aware payload filters.
- Neo4j nodes include `:Tenant` labels or `tenant_id` property.
- MinIO bucket structure: `tenant-{tenant_id}/documents/...`

### 5.2 User Roles & Permissions

| Role | Scope | Capabilities |
|------|-------|--------------|
| Super Admin | Platform | Manage tenants, monitor usage, manage subscriptions, view platform logs |
| Tenant Admin | Tenant | Create projects, KBs, schemas, rules, mappings, output templates; approve indexing; manage tenant users |
| Reviewer | Tenant | Review AI outputs, approve/reject results, add comments |
| User | Tenant | Upload documents, run extraction jobs, view/export outputs |
| API Service Account | Tenant | Programmatic access via API keys (read-only or read-write) |

### 5.3 Permission Matrix

| Resource | Super Admin | Tenant Admin | Reviewer | User | API Service |
|----------|-------------|--------------|----------|------|-------------|
| Tenants | CRUD | - | - | - | - |
| Users | CRUD | CRUD | R | R | - |
| Projects | CRUD all | CRUD own | R | R | R |
| Knowledge Bases | R all | CRUD | R | R | R |
| Documents in KB | R all | CRUD | R | R | R |
| Schemas | R all | CRUD | R | - | R |
| Rules | R all | CRUD | R | - | R |
| Mappings | R all | CRUD | R | - | R |
| Output Templates | R all | CRUD | R | - | R |
| Jobs | R all | CRUD | RU | CRU | RU |
| Outputs | R all | R | RU | RU | R |
| Audit Logs | R all | R own | R limited | R own | - |

**R** = Read, **C** = Create, **U** = Update, **D** = Delete.

---

## 6. Backend Module Specifications (Python/FastAPI)

### 6.1 Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app, lifespan, middleware
│   ├── config.py               # Pydantic settings from env
│   ├── dependencies.py         # DB sessions, auth, tenant context
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py         # login, refresh, logout, password reset
│   │   │   ├── tenants.py      # super admin tenant management
│   │   │   ├── users.py        # user CRUD + role assignment
│   │   │   ├── projects.py     # project CRUD
│   │   │   ├── knowledge_bases.py
│   │   │   ├── documents.py
│   │   │   ├── schemas.py
│   │   │   ├── rules.py
│   │   │   ├── mappings.py
│   │   │   ├── output_templates.py
│   │   │   ├── jobs.py
│   │   │   ├── outputs.py
│   │   │   ├── review.py
│   │   │   └── audit_logs.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py         # JWT, password hashing, RBAC
│   │   ├── exceptions.py       # custom exceptions
│   │   └── audit.py            # audit log decorator/service
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py             # SQLAlchemy base, mixins
│   │   ├── session.py          # engine, session factory
│   │   └── models.py           # all ORM models
│   ├── schemas/                # Pydantic request/response models
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── tenant.py
│   │   ├── user.py
│   │   ├── project.py
│   │   ├── knowledge_base.py
│   │   ├── document.py
│   │   ├── schema.py
│   │   ├── rule.py
│   │   ├── mapping.py
│   │   ├── output_template.py
│   │   ├── job.py
│   │   ├── output.py
│   │   ├── review.py
│   │   └── audit.py
│   ├── services/               # Business logic
│   │   ├── __init__.py
│   │   ├── tenant_service.py
│   │   ├── user_service.py
│   │   ├── project_service.py
│   │   ├── kb_service.py
│   │   ├── document_service.py
│   │   ├── schema_service.py
│   │   ├── rule_service.py
│   │   ├── mapping_service.py
│   │   ├── output_template_service.py
│   │   ├── job_service.py
│   │   ├── extraction_service.py
│   │   ├── review_service.py
│   │   ├── output_service.py
│   │   └── audit_service.py
│   ├── agents/                 # LangGraph agents
│   │   ├── __init__.py
│   │   ├── graph.py            # main LangGraph workflow
│   │   ├── state.py            # AgentState typed dict
│   │   ├── nodes/
│   │   │   ├── classification_node.py
│   │   │   ├── structure_extraction_node.py
│   │   │   ├── knowledge_resolution_node.py
│   │   │   ├── retrieval_node.py
│   │   │   ├── schema_extraction_node.py
│   │   │   ├── rule_execution_node.py
│   │   │   ├── normalization_node.py
│   │   │   ├── validation_node.py
│   │   │   ├── self_rag_node.py
│   │   │   ├── corrective_rag_node.py
│   │   │   ├── evidence_node.py
│   │   │   └── output_node.py
│   │   └── tools/
│   │       ├── qdrant_search.py
│   │       ├── bm25_search.py
│   │       ├── neo4j_search.py
│   │       ├── historical_search.py
│   │       └── multi_hop_search.py
│   ├── extraction/             # OCR, layout, table extraction
│   │   ├── __init__.py
│   │   ├── ocr/
│   │   │   ├── gemini_ocr.py
│   │   │   ├── paddle_ocr.py
│   │   │   └── tesseract_ocr.py
│   │   ├── tables/
│   │   │   ├── camelot_extractor.py
│   │   │   └── pdfplumber_extractor.py
│   │   ├── layout/
│   │   │   └── layout_analyzer.py
│   │   └── pipeline.py
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── vector_rag.py
│   │   ├── keyword_rag.py
│   │   ├── graph_rag.py
│   │   ├── historical_rag.py
│   │   ├── multi_hop_rag.py
│   │   └── retriever.py
│   ├── graph/
│   │   ├── __init__.py
│   │   ├── neo4j_client.py
│   │   └── builders/
│   │       ├── standard_graph.py
│   │       └── document_graph.py
│   ├── storage/
│   │   ├── __init__.py
│   │   ├── minio_client.py
│   │   └── file_manager.py
│   ├── queue/
│   │   ├── __init__.py
│   │   ├── rabbitmq_client.py
│   │   └── worker.py
│   ├── cache/
│   │   ├── __init__.py
│   │   └── redis_client.py
│   └── utils/
│       ├── __init__.py
│       ├── validators.py
│       ├── exporters.py
│       └── logging.py
├── tests/
│   ├── unit/
│   ├── integration/
│   └── conftest.py
├── alembic/                    # DB migrations
├── optional/
│   └── docker/                 # Docker files (optional, not required)
│       ├── Dockerfile
│       └── docker-compose.yml
├── requirements.txt
├── pyproject.toml
└── .env.example
```

### 6.2 Environment Variables (.env.example)

```env
# Application
APP_NAME=AKIP
APP_ENV=development
DEBUG=true
SECRET_KEY=change-me-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# MySQL
MYSQL_HOST=mysql
MYSQL_PORT=3306
MYSQL_USER=akip
MYSQL_PASSWORD=akip_password
MYSQL_DB=akip

# Redis
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_DB=0

# RabbitMQ
RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672
RABBITMQ_USER=akip
RABBITMQ_PASSWORD=akip_password

# Qdrant
QDRANT_HOST=qdrant
QDRANT_PORT=6333
QDRANT_COLLECTION=akip_chunks

# Neo4j
NEO4J_URI=bolt://neo4j:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=akip_password

# MinIO
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=akip_access
MINIO_SECRET_KEY=akip_secret
MINIO_BUCKET=akip-documents
MINIO_USE_SSL=false

# LLM / OCR / Embeddings
LLM_PROVIDER=gemma
LLM_MODEL=gemma-4-31b
LLM_API_BASE=http://llm-server:8000/v1
LLM_API_KEY=
EMBEDDING_MODEL=embeddinggemma
EMBEDDING_API_BASE=http://llm-server:8000/v1
GEMINI_API_KEY=

# Extraction Workers
MAX_PAGES_PER_JOB=1000
MAX_DOCUMENTS_PER_JOB=7
WORKER_CONCURRENCY=4
```

---

## 7. Database Schema (MySQL)

### 7.1 ORM Base & Mixins

Every table must include:

- `id`: UUID, primary key
- `tenant_id`: UUID, foreign key → tenants.id, NOT NULL, indexed
- `created_at`: datetime, default now
- `updated_at`: datetime, auto-update
- `created_by`: UUID, foreign key → users.id (nullable)
- `updated_by`: UUID, foreign key → users.id (nullable)
- `is_deleted`: boolean, default false (soft delete)

All queries must filter by `tenant_id` + `is_deleted = false`.

### 7.2 Core Tables

#### `tenants`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| name | VARCHAR(255) | Organization name |
| slug | VARCHAR(100) | Unique subdomain identifier |
| plan | ENUM | free, starter, professional, enterprise |
| status | ENUM | active, suspended, pending |
| max_users | INT | Plan limit |
| max_projects | INT | Plan limit |
| max_storage_gb | INT | Plan limit |
| settings | JSON | Tenant-specific config |
| created_at | datetime | |
| updated_at | datetime | |

#### `users`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| email | VARCHAR(255) | Unique per tenant |
| password_hash | VARCHAR(255) | Argon2id |
| full_name | VARCHAR(255) | |
| role | ENUM | super_admin, tenant_admin, reviewer, user, api_service |
| status | ENUM | active, inactive, pending |
| last_login_at | datetime | |
| mfa_enabled | boolean | Future |
| created_at | datetime | |
| updated_at | datetime | |

#### `projects`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| name | VARCHAR(255) | |
| description | TEXT | |
| status | ENUM | active, archived |
| settings | JSON | |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `knowledge_bases`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| project_id | UUID FK | nullable |
| name | VARCHAR(255) | |
| description | TEXT | |
| status | ENUM | draft, pending_approval, approved, archived |
| embedding_model | VARCHAR(100) | default from config |
| graph_status | ENUM | not_built, building, ready, failed |
| settings | JSON | chunk size, overlap, etc. |
| approved_by | UUID FK | nullable |
| approved_at | datetime | nullable |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `documents`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| knowledge_base_id | UUID FK | |
| file_name | VARCHAR(500) | |
| file_size_bytes | BIGINT | |
| mime_type | VARCHAR(100) | |
| storage_key | VARCHAR(500) | MinIO key |
| page_count | INT | |
| status | ENUM | uploaded, parsing, parsed, indexing, pending_approval, approved, rejected, failed |
| document_type | ENUM | tender, datasheet, standard, drawing, specification, manual, catalog, other |
| classification_confidence | FLOAT | 0-1 |
| parsed_data | JSON | extracted structure, text, tables, references |
| metadata | JSON | custom document metadata |
| approved_by | UUID FK | nullable |
| approved_at | datetime | nullable |
| rejection_reason | TEXT | nullable |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `chunks` (Qdrant payload mirror + MySQL index)

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| document_id | UUID FK | |
| knowledge_base_id | UUID FK | |
| qdrant_id | VARCHAR(100) | Qdrant point ID |
| content_type | ENUM | text, table, clause, heading, reference, image_description |
| content | TEXT | Raw text content |
| page_number | INT | |
| section | VARCHAR(500) | |
| metadata | JSON | bounding box, source table id, etc. |

#### `schemas`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| project_id | UUID FK | nullable |
| name | VARCHAR(255) | e.g., "Cable BOM Schema" |
| description | TEXT | |
| fields | JSON | Array of field definitions (see 7.3) |
| version | INT | |
| is_active | boolean | |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `field_definition` JSON Schema (stored in `schemas.fields`)

```json
[
  {
    "id": "field_uuid",
    "name": "core",
    "label": "Core Count",
    "type": "integer",
    "required": true,
    "description": "Number of cores in the cable",
    "validation": {
      "min": 1,
      "max": 100
    },
    "default": null,
    "group": "electrical",
    "search_hints": ["core", "cores", "number of cores"]
  }
]
```

Supported types: `string`, `integer`, `float`, `boolean`, `enum`, `array`, `date`, `object`.

#### `rules`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| schema_id | UUID FK | |
| name | VARCHAR(255) | |
| description | TEXT | |
| version | INT | |
| condition | JSON | Rule condition tree |
| actions | JSON | Actions to execute |
| priority | INT | Execution order |
| is_active | boolean | |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `rule_condition` JSON Example

```json
{
  "operator": "AND",
  "conditions": [
    { "field": "core", "operator": "==", "value": 1 },
    { "field": "cp", "operator": "==", "value": "C" }
  ]
}
```

#### `rule_action` JSON Example

```json
[
  { "action": "set", "field": "inner_sheath", "value": "---" },
  { "action": "derive", "field": "total_weight", "expression": "core * weight_per_core" }
]
```

#### `mappings`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| name | VARCHAR(255) | |
| mapping_type | ENUM | exact, regex, fuzzy, synonym |
| source_pattern | VARCHAR(500) | Original value or pattern |
| target_value | VARCHAR(500) | Normalized value |
| priority | INT | |
| is_active | boolean | |

#### `output_templates`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| schema_id | UUID FK | |
| name | VARCHAR(255) | |
| format | ENUM | json, excel, csv, rest_api, sap_template, erp_template, custom |
| template_config | JSON | Column mapping, formatting rules, API endpoint, etc. |
| file_template | VARCHAR(500) | MinIO key to stored template file (nullable) |
| is_active | boolean | |

#### `jobs`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| project_id | UUID FK | |
| schema_id | UUID FK | |
| name | VARCHAR(255) | |
| status | ENUM | pending, parsing, extracting, validating, reviewing, approved, rejected, completed, failed |
| mode | ENUM | automated, enterprise_review |
| document_ids | JSON | Array of document UUIDs (max 7) |
| configuration | JSON | Selected rules, mappings, output templates, RAG settings |
| progress | JSON | Per-stage progress tracking |
| error_log | TEXT | |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `extractions` (3-layer storage)

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| job_id | UUID FK | |
| layer | ENUM | raw, normalized, approved |
| record_index | INT | Row/item index in output |
| data | JSON | Extracted field values |
| evidence | JSON | Per-field evidence object |
| confidence | FLOAT | Overall record confidence |
| status | ENUM | pending, validated, approved, rejected |
| approved_by | UUID FK | nullable |
| approved_at | datetime | nullable |
| review_comments | TEXT | nullable |
| version | INT | Immutable version |
| created_by | UUID FK | |
| updated_by | UUID FK | |

#### `audit_logs`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| tenant_id | UUID FK | |
| user_id | UUID FK | nullable (system actions) |
| action | VARCHAR(100) | create, update, delete, approve, reject, login, export, etc. |
| resource_type | VARCHAR(100) | tenant, user, project, kb, document, schema, rule, job, extraction, output |
| resource_id | UUID | |
| old_values | JSON | nullable |
| new_values | JSON | nullable |
| ip_address | VARCHAR(50) | nullable |
| user_agent | TEXT | nullable |
| created_at | datetime | |

---

## 8. API Design (FastAPI)

### 8.1 Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/v1/auth/login | JWT login (email + password) |
| POST | /api/v1/auth/refresh | Refresh access token |
| POST | /api/v1/auth/logout | Invalidate tokens |
| POST | /api/v1/auth/password-reset | Initiate password reset |
| POST | /api/v1/auth/change-password | Change password (authenticated) |

### 8.2 Core CRUD Endpoints

All endpoints below require `Authorization: Bearer <token>` and infer `tenant_id` from the token.

| Resource | Endpoints |
|----------|-----------|
| Tenants | GET/POST /api/v1/tenants, GET/PUT/DELETE /api/v1/tenants/{id} |
| Users | GET/POST /api/v1/users, GET/PUT/DELETE /api/v1/users/{id} |
| Projects | GET/POST /api/v1/projects, GET/PUT/DELETE /api/v1/projects/{id} |
| Knowledge Bases | GET/POST /api/v1/knowledge-bases, GET/PUT/DELETE /api/v1/knowledge-bases/{id} |
| Documents | POST /api/v1/knowledge-bases/{id}/documents (upload), GET /api/v1/documents/{id}, PUT /api/v1/documents/{id}/approve, PUT /api/v1/documents/{id}/reject |
| Schemas | GET/POST /api/v1/schemas, GET/PUT/DELETE /api/v1/schemas/{id}, POST /api/v1/schemas/{id}/clone |
| Rules | GET/POST /api/v1/rules, GET/PUT/DELETE /api/v1/rules/{id} |
| Mappings | GET/POST /api/v1/mappings, GET/PUT/DELETE /api/v1/mappings/{id}, POST /api/v1/mappings/bulk-import |
| Output Templates | GET/POST /api/v1/output-templates, GET/PUT/DELETE /api/v1/output-templates/{id} |
| Jobs | POST /api/v1/jobs (create + enqueue), GET /api/v1/jobs, GET /api/v1/jobs/{id}, GET /api/v1/jobs/{id}/status, DELETE /api/v1/jobs/{id} |
| Extractions/Review | GET /api/v1/jobs/{id}/extractions, PUT /api/v1/jobs/{id}/extractions/{record_id}/approve, PUT /api/v1/jobs/{id}/extractions/{record_id}/reject, POST /api/v1/jobs/{id}/extractions/{record_id}/comments |
| Outputs | GET /api/v1/jobs/{id}/outputs, POST /api/v1/jobs/{id}/export/{format}, GET /api/v1/jobs/{id}/download/{output_id} |
| Audit Logs | GET /api/v1/audit-logs, GET /api/v1/audit-logs/{id} |

### 8.3 Key Request/Response Examples

#### Create Job

**Request:**

```json
POST /api/v1/jobs
{
  "project_id": "uuid",
  "schema_id": "uuid",
  "name": "Tender Extraction Job #1",
  "document_ids": ["doc-1", "doc-2", "doc-3"],
  "mode": "enterprise_review",
  "configuration": {
    "rule_ids": ["rule-1", "rule-2"],
    "mapping_ids": ["map-1"],
    "output_template_ids": ["template-1"],
    "rag_settings": {
      "vector_top_k": 5,
      "bm25_top_k": 5,
      "graph_hops": 2,
      "enable_historical": true,
      "enable_multi_hop": true
    }
  }
}
```

**Response:**

```json
{
  "id": "job-uuid",
  "tenant_id": "tenant-uuid",
  "status": "pending",
  "created_at": "2026-06-19T10:00:00Z",
  "message": "Job queued successfully"
}
```

#### Extraction Result

```json
{
  "record_index": 1,
  "data": {
    "core": 1,
    "cp": "C",
    "inner_sheath": "---",
    "armour": "GI_Wire"
  },
  "evidence": {
    "core": {
      "value": 1,
      "confidence": 0.998,
      "source_document": "MR.pdf",
      "source_page": 42,
      "source_section": "Clause 3.2",
      "source_chunk_id": "chunk-uuid",
      "extraction_method": "schema_extraction_agent"
    },
    "inner_sheath": {
      "value": "---",
      "confidence": 1.0,
      "source_document": "rule_engine",
      "source_page": null,
      "source_section": null,
      "extraction_method": "rule_execution_agent"
    },
    "armour": {
      "value": "GI_Wire",
      "confidence": 0.992,
      "source_document": "MR.pdf",
      "source_page": 42,
      "source_section": "Table 2",
      "source_chunk_id": "chunk-uuid",
      "extraction_method": "schema_extraction_agent + normalization"
    }
  },
  "confidence": 0.996,
  "status": "pending"
}
```

---

## 9. Multi-Agent Pipeline (LangGraph)

### 9.1 AgentState

```python
class AgentState(TypedDict):
    tenant_id: str
    job_id: str
    schema_id: str
    document_ids: List[str]
    configuration: dict
    documents: List[dict]          # parsed document data
    classifications: List[dict]    # doc type classification
    structures: List[dict]         # extracted sections/tables/refs
    knowledge: dict              # resolved standards/clauses
    retrieved_chunks: List[dict]  # from all RAGs
    extracted_records: List[dict] # schema extraction output
    ruled_records: List[dict]    # after rule execution
    normalized_records: List[dict] # after mapping normalization
    validated_records: List[dict] # after validation
    self_rag_score: float
    needs_re retrieval: bool
    final_output: dict
    evidence: dict
    errors: List[str]
    logs: List[str]
```

### 9.2 Agent Graph Flow

```mermaid
graph TD
    A[Start] --> B[Document Classification Agent]
    B --> C[Structure Extraction Agent]
    C --> D[Knowledge Resolution Agent]
    D --> E[Retrieval Agent]
    E --> F[Schema Extraction Agent]
    F --> G[Rule Execution Agent]
    G --> H[Normalization Agent]
    H --> I[Validation Agent]
    I --> J[Self-RAG Agent]
    J --> K{Confidence OK?}
    K -->|No| L[Corrective-RAG Agent]
    L --> E
    K -->|Yes| M[Evidence Agent]
    M --> N[Output Agent]
    N --> O[End]
```

### 9.3 Agent Definitions

| # | Agent | Responsibility | Input | Output |
|---|-------|---------------|-------|--------|
| 1 | Document Classification Agent | Classify document type (tender, datasheet, standard, drawing, specification) and confidence | Document text, layout, images | `document_type`, `confidence` |
| 2 | Structure Extraction Agent | Extract sections, tables, headings, references, images, clauses | Parsed document | Structured document object |
| 3 | Knowledge Resolution Agent | Resolve standards, clauses, references, cross-references | Structures, KB chunks | Resolved knowledge map |
| 4 | Retrieval Agent | Orchestrate vector, BM25, graph, historical, and multi-hop retrieval | Query from schema fields, KB | Aggregated relevant chunks |
| 5 | Schema Extraction Agent | Extract values for each schema field using LLM + retrieval context | Schema, retrieved chunks, structures | Raw extracted records |
| 6 | Rule Execution Agent | Apply IF/THEN/ELSE rules to derive or override fields | Raw records, rules | Rule-enriched records |
| 7 | Normalization Agent | Apply mapping rules to normalize values | Rule-enriched records, mappings | Normalized records |
| 8 | Validation Agent | Check missing values, conflicts, KB contradictions, range violations | Normalized records, schema validation | Validation report + flagged records |
| 9 | Self-RAG Agent | Validate answer quality and confidence per field | Validated records + evidence | Quality score, per-field confidence |
| 10 | Corrective-RAG Agent | Re-run retrieval with refined queries if confidence is low | Low-confidence fields | New retrieved chunks |
| 11 | Evidence Agent | Generate source references for every value | Final records, chunks, rules | Evidence map per field |
| 12 | Output Agent | Produce final output in configured format(s) | Final records, output templates | JSON/Excel/CSV/API payload |

### 9.4 Retrieval Agent Logic

For each schema field or extraction query, the Retrieval Agent:

1. Runs **Vector RAG** (Qdrant) with semantic search.
2. Runs **Keyword RAG** (BM25 over MySQL chunks + optional Elasticsearch).
3. Runs **Graph RAG** (Neo4j) to find related standards → parts → clauses → tables → properties.
4. Runs **Historical RAG** to find similar approved outputs from previous jobs.
5. Runs **Multi-Hop RAG** for reference resolution (e.g., IS1554 → Table 2 → Thickness).
6. Deduplicates and reranks results by relevance + source reliability.
7. Returns top-K chunks to the Schema Extraction Agent.

---

## 10. RAG Architecture (Detailed)

### 10.1 Vector RAG (Qdrant)

- **Collection:** `akip_chunks`
- **Payload per point:**
  - `tenant_id`
  - `document_id`
  - `knowledge_base_id`
  - `content_type`
  - `content`
  - `page_number`
  - `section`
  - `metadata`
- **Search:** Filter by `tenant_id` and `knowledge_base_id` before vector search.
- **Embedding model:** `embeddinggemma` (configurable via env).
- **Chunking strategy:** 512 tokens with 50 token overlap, preserve table boundaries.

### 10.2 Keyword RAG (BM25)

- Use `rank_bm25` Python library or Elasticsearch over MySQL `chunks` table.
- Index full-text search on `content` + `section`.
- Combine with schema field synonyms and search hints.

### 10.3 Graph RAG (Neo4j)

**Knowledge Graph Schema:**

```cypher
(:Tenant {id})
(:Standard {id, name, code, tenant_id})
(:Part {id, name, tenant_id})
(:Clause {id, number, title, tenant_id})
(:Table {id, number, title, tenant_id})
(:Property {id, name, value, unit, tenant_id})
(:Document {id, file_name, tenant_id})
(:Chunk {id, content_type, tenant_id})

(:Standard)-[:HAS_PART]->(:Part)
(:Part)-[:HAS_CLAUSE]->(:Clause)
(:Clause)-[:HAS_TABLE]->(:Table)
(:Table)-[:HAS_PROPERTY]->(:Property)
(:Document)-[:HAS_CHUNK]->(:Chunk)
(:Chunk)-[:REFERENCES]->(:Standard|Clause|Table|Property)
(:Property)-[:RELATED_TO]->(:Property)
```

**Graph RAG Query Pattern:**

```cypher
MATCH (t:Tenant {id: $tenant_id})-[:OWNS]->(s:Standard {code: $standard_code})
MATCH (s)-[:HAS_PART*0..2]->(p)-[:HAS_CLAUSE]->(c)-[:HAS_TABLE]->(tbl)-[:HAS_PROPERTY]->(prop)
WHERE prop.name CONTAINS $property_name
RETURN s, p, c, tbl, prop
```

### 10.4 Historical RAG

- Store approved `extractions` layer as retrievable examples.
- For each schema field, query similar past records.
- Use vector embeddings of record summaries + schema context.
- Weight: recent approvals > older approvals.

### 10.5 Multi-Hop RAG

- Detect references like `IS1554 Table 2` in documents.
- Resolve reference chain: Standard → Part → Clause → Table → Property.
- Use graph traversal + LLM reasoning to fill missing hops.

---

## 11. Document Intelligence Engine

### 11.1 Ingestion Pipeline

```
Upload File
  ↓
File Validation (type, size, tenant quota)
  ↓
Store in MinIO (tenant-{id}/documents/{kb_id}/{doc_id}/{filename})
  ↓
Queue Parse Job (RabbitMQ)
  ↓
Worker:
  1. OCR / Text extraction
  2. Layout analysis (tables, headings, clauses, references, images)
  3. Table extraction (Camelot → PDFPlumber fallback)
  4. Document classification
  5. Chunking + embedding
  6. Index preview generation
  ↓
Pending Admin Approval
  ↓
If approved:
  - Insert chunks into Qdrant
  - Build/update Neo4j knowledge graph
  - Mark document as approved
  - Log audit
```

### 11.2 OCR Layer

| Engine | Role | Fallback Order |
|--------|------|----------------|
| Gemini Vision | Primary for complex drawings/scanned PDFs | 1st |
| PaddleOCR | Fallback for Chinese/English mixed docs | 2nd |
| Tesseract | Fallback for simple text PDFs | 3rd |

### 11.3 Table Extraction

| Engine | Role | Fallback Order |
|--------|------|----------------|
| Camelot | Primary for structured PDF tables | 1st |
| PDFPlumber | Fallback for scanned/complex tables | 2nd |
| Gemini Vision | Last resort for image-based tables | 3rd |

### 11.4 Layout Analysis

Extract and tag:

- Headings / Titles
- Clauses / Sub-clauses
- Tables (with cells)
- References (e.g., "as per IS1554")
- Images / Drawings (with descriptions)
- Footnotes
- Page headers/footers

Store as structured chunks with metadata including bounding boxes and page numbers.

---

## 12. Frontend Specifications (Next.js)

### 12.1 Project Structure

```
frontend/
├── app/
│   ├── (auth)/
│   │   ├── login/page.tsx
│   │   ├── reset-password/page.tsx
│   │   └── layout.tsx
│   ├── (dashboard)/
│   │   ├── layout.tsx
│   │   ├── page.tsx                    # dashboard home
│   │   ├── projects/page.tsx
│   │   ├── knowledge-bases/page.tsx
│   │   ├── knowledge-bases/[id]/page.tsx
│   │   ├── documents/page.tsx
│   │   ├── schemas/page.tsx
│   │   ├── schemas/[id]/page.tsx
│   │   ├── rules/page.tsx
│   │   ├── mappings/page.tsx
│   │   ├── output-templates/page.tsx
│   │   ├── jobs/page.tsx
│   │   ├── jobs/[id]/page.tsx          # job status + results
│   │   ├── jobs/[id]/review/page.tsx   # human review screen
│   │   ├── users/page.tsx
│   │   ├── audit-logs/page.tsx
│   │   └── settings/page.tsx
│   ├── api/                            # Next.js API routes (optional proxy)
│   ├── globals.css
│   └── layout.tsx
├── components/
│   ├── ui/                             # ShadCN base components
│   ├── layout/
│   │   ├── Sidebar.tsx
│   │   ├── Header.tsx
│   │   └── TenantSwitcher.tsx
│   ├── forms/
│   │   ├── SchemaBuilder.tsx
│   │   ├── RuleBuilder.tsx
│   │   ├── MappingBuilder.tsx
│   │   └── OutputTemplateBuilder.tsx
│   ├── data/
│   │   ├── DocumentUploader.tsx
│   │   ├── KnowledgeBaseManager.tsx
│   │   ├── JobRunner.tsx
│   │   └── ReviewPanel.tsx
│   └── visualization/
│       ├── EvidencePopover.tsx
│       ├── ConfidenceBadge.tsx
│       └── GraphPreview.tsx
├── lib/
│   ├── api.ts                          # Axios/Fetch API client
│   ├── auth.ts
│   ├── constants.ts
│   └── utils.ts
├── hooks/
│   ├── useAuth.ts
│   ├── useTenant.ts
│   ├── useJobs.ts
│   └── useDocuments.ts
├── types/
│   └── index.ts
├── public/
├── next.config.js
├── tailwind.config.ts
├── package.json
└── tsconfig.json
```

### 12.2 Key Pages & Components

#### Dashboard Home

- Show active projects, recent jobs, pending reviews, KB status.
- Charts: extraction accuracy, job success rate, pending approvals.

#### Knowledge Base Page

- List KBs with status.
- Upload documents (drag-drop, progress bar).
- Document list with status: parsed, pending approval, approved, rejected.
- Approve/Reject buttons with reason modal.
- Index preview panel showing extracted chunks.

#### Schema Builder

- Visual form builder: add fields, set type, required, validation, default.
- Drag-and-drop field reordering.
- Field grouping (tabs/cards).
- Import/export schema JSON.
- Live preview of output structure.

#### Rule Builder

- Visual IF/THEN builder:
  - Add conditions (field, operator, value).
  - Add AND/OR groups.
  - Add actions (set field, derive field, validate field).
- Rule version history.
- Test rule against sample data.

#### Mapping Builder

- Table of source → target mappings.
- Bulk import via CSV/Excel.
- Mapping type selector (exact, regex, fuzzy, synonym).
- Test mapping on sample input.

#### Job Runner

- Select project, schema, documents.
- Select rules, mappings, output templates.
- Configure RAG settings.
- Submit job and show real-time progress (SSE/WebSocket).
- Display results + errors.

#### Review Panel

- Spreadsheet-like grid of extracted records.
- Each cell shows value + confidence badge.
- Click cell → EvidencePopover showing source document, page, section, chunk text.
- Inline edit values.
- Approve/reject per record or per job.
- Add comments.
- Export approved output.

### 12.3 State Management

- Use **React Query (TanStack Query)** for server state.
- Use **Zustand** for client state (auth, tenant, UI preferences).
- Use **Server-Sent Events (SSE)** for job progress updates.

### 12.4 API Client Pattern

```typescript
// lib/api.ts
import axios from 'axios';

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (res) => res,
  async (err) => {
    if (err.response?.status === 401) {
      // try refresh token, redirect to login if fails
    }
    return Promise.reject(err);
  }
);
```

---

## 13. Security & Compliance

### 13.1 Authentication

- JWT access tokens (short-lived, 30 minutes).
- Refresh tokens (7 days, stored in httpOnly cookie or secure storage).
- Password policy: min 12 chars, mixed case, number, symbol.
- Argon2id for password hashing.
- Optional MFA (Phase 2).

### 13.2 Authorization

- RBAC enforced in API layer and service layer.
- Decorators: `@require_role('tenant_admin')`, `@require_permission('schemas:write')`.
- Tenant isolation check on every query.

### 13.3 Data Protection

- AES-256 encryption for sensitive data at rest (credentials, API keys, PII).
- TLS 1.3 for data in transit.
- MinIO bucket policies per tenant.
- Document access logged in audit log.

### 13.4 Audit Logging

Mandatory audit events:

- User login/logout
- Tenant create/update
- User create/update/delete
- KB create/approve
- Document upload/approve/reject
- Schema/rule/mapping/template changes
- Job create/delete/export
- Extraction approve/reject
- All output downloads

---

## 14. Deployment Architecture

### 14.1 Local Development (Primary, No Docker)

Development runs directly on the host machine. Services are installed natively (Windows/Linux/Mac) or use portable binaries.

**Windows Local Stack:**

| Service | Install Method | Default Port |
|---------|---------------|--------------|
| MySQL | XAMPP or MySQL Community | 3306 |
| Redis | Memurai or Redis-Windows | 6379 |
| RabbitMQ | Erlang + RabbitMQ installer | 5672 |
| Qdrant | Standalone `qdrant.exe` | 6333 |
| Neo4j | Neo4j Desktop / Community | 7687 |
| MinIO | Standalone `minio.exe` | 9000 |
| Backend | Python venv + uvicorn | 8000 |
| Frontend | Node.js + Next.js | 3000 |

**Start Commands:**

```cmd
:: Backend
cd backend
.venv\Scripts\uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

:: Frontend
cd frontend
npm run dev
```

All service URLs point to `localhost`. See `LOCAL_SETUP.md` for detailed per-service installation steps.

### 14.2 Docker (Optional, Future)

Docker files are provided in `backend/optional/docker/` for teams that prefer containers. Not required for local development.

```
┌─────────────────────────────────────────┐
│              Ingress (TLS)              │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│         Next.js Frontend              │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│         FastAPI Backend               │
└─────────────────┬───────────────────────┘
                  │
    ┌─────────────┼─────────────┐
    ▼             ▼             ▼
 MySQL       RabbitMQ       Redis
    ▲             ▲             ▲
    └─────────────┴─────────────┘
                  │
    ┌─────────────┼─────────────┐
    ▼             ▼             ▼
  Qdrant       Neo4j        MinIO
```

### 14.3 Production SaaS (Future)

- Kubernetes + Helm chart (kept in `optional/k8s/`)
- Horizontal Pod Autoscaling for workers.
- MySQL read replicas, Qdrant/Neo4j clustering.
- Same codebase, different deployment target.

### 14.4 On-Premise (Future)

- Same codebase.
- Helm chart with configurable storage backends.
- Air-gapped mode with local LLM/OCR.

---

## 15. Implementation Roadmap

### Phase 1: Foundation (Weeks 1-4)

- [ ] Project scaffolding (FastAPI + Next.js, local dev setup)
- [ ] MySQL schema + migrations (tenants, users, projects, KB, documents)
- [ ] Auth (JWT + RBAC)
- [ ] Tenant/user management APIs + UI
- [ ] File upload to MinIO
- [ ] Basic document parsing (text + tables)

### Phase 2: Knowledge Base (Weeks 5-8)

- [ ] KB creation + approval workflow
- [ ] Qdrant integration + chunking + embeddings
- [ ] Neo4j integration + knowledge graph building
- [ ] Document classification agent
- [ ] Structure extraction agent
- [ ] Index preview UI
- [ ] Admin approval UI

### Phase 3: Schema & Rules (Weeks 9-12)

- [ ] Schema builder backend + frontend
- [ ] Rule builder backend + frontend
- [ ] Rule engine execution
- [ ] Mapping builder
- [ ] Output template builder
- [ ] Versioning for schemas/rules/mappings/templates

### Phase 4: Extraction Pipeline (Weeks 13-20)

- [ ] LangGraph graph setup
- [ ] Retrieval agent (5 RAG types)
- [ ] Schema extraction agent
- [ ] Rule execution agent
- [ ] Normalization agent
- [ ] Validation agent
- [ ] Self-RAG + Corrective-RAG
- [ ] Evidence agent
- [ ] Output agent
- [ ] Job queue + workers
- [ ] Job progress tracking (SSE)

### Phase 5: Review & Output (Weeks 21-24)

- [ ] Review screen with evidence popovers
- [ ] Approve/reject workflow
- [ ] 3-layer extraction storage (raw, normalized, approved)
- [ ] Export: JSON, Excel, CSV
- [ ] REST API output delivery
- [ ] SAP/ERP template output (placeholder)

### Phase 6: Polish & Launch (Weeks 25-28)

- [ ] Audit logs
- [ ] Security hardening
- [ ] Docker / Kubernetes packaging (optional, for production teams)
- [ ] Monitoring (Prometheus/Grafana)
- [ ] Load testing
- [ ] Documentation
- [ ] Pilot with 1-2 tenants

---

## 16. Acceptance Criteria & Definition of Done

### 16.1 Backend Acceptance Criteria

- [ ] All API endpoints return consistent JSON with proper HTTP status codes.
- [ ] Tenant isolation is enforced; no cross-tenant data leaks possible.
- [ ] JWT authentication + RBAC works for all roles.
- [ ] File upload supports all listed formats, with size limits.
- [ ] Document parsing produces structured output with page numbers and sections.
- [ ] Chunks are stored in Qdrant with tenant-aware filters.
- [ ] Knowledge graph is built for standards/clauses/tables/properties.
- [ ] Schema builder supports all field types and validation rules.
- [ ] Rule engine supports IF/ELSE/AND/OR/comparisons/math operators.
- [ ] Multi-RAG pipeline returns relevant chunks for extraction queries.
- [ ] LangGraph pipeline completes a job end-to-end with evidence attached.
- [ ] NOT_FOUND is returned when evidence is missing (no hallucination).
- [ ] 3-layer extraction storage maintains immutable history.
- [ ] Audit logs capture all mandatory events.
- [ ] All errors are logged and surfaced to users meaningfully.

### 16.2 Frontend Acceptance Criteria

- [ ] Login page authenticates and stores tokens securely.
- [ ] Sidebar shows role-based navigation.
- [ ] Dashboard shows relevant metrics and recent activity.
- [ ] KB page supports upload, status tracking, and admin approval.
- [ ] Schema builder is visual and exports valid JSON.
- [ ] Rule builder is visual and can test rules live.
- [ ] Mapping builder supports bulk import.
- [ ] Job runner submits jobs and shows real-time progress.
- [ ] Review panel shows evidence per cell with confidence badges.
- [ ] Approved outputs can be exported in JSON/Excel/CSV.
- [ ] UI is responsive and works on desktop/tablet.

### 16.3 System Acceptance Criteria

- [ ] All backend services start and connect on localhost (no Docker required).
- [ ] Optional Docker packaging works if needed (verified in CI).
- [ ] Platform supports 7 documents / 1000 pages per job.
- [ ] Workers scale horizontally.
- [ ] Hallucination rate <0.1% on test benchmark.
- [ ] Evidence coverage 100% on test benchmark.
- [ ] Uptime 99.9% in production monitoring.

---

## 17. Appendices

### 17.1 Glossary

| Term | Definition |
|------|------------|
| KB | Knowledge Base |
| RAG | Retrieval-Augmented Generation |
| BOM | Bill of Materials |
| BOQ | Bill of Quantities |
| OCR | Optical Character Recognition |
| SSE | Server-Sent Events |
| RBAC | Role-Based Access Control |
| JWT | JSON Web Token |
| EPC | Engineering, Procurement, Construction |

### 17.2 Example Domain: Cable BOM

Use this as a reference implementation test case.

**Schema Fields:**

- `core` (integer)
- `cp` (string, enum)
- `inner_sheath` (string)
- `armour` (string, mapped)
- `outer_sheath` (string)
- `voltage_grade` (string)

**Rule:**

```
IF core = 1 AND cp = "C"
THEN inner_sheath = "---"
```

**Mapping:**

```
"Galvanized Steel Wire Armour" → "GI_Wire"
```

**Output Template:**

Excel with columns: `Core`, `CP`, `Inner Sheath`, `Armour`, `Outer Sheath`, `Voltage Grade`.

### 17.3 Risk & Mitigation

| Risk | Mitigation |
|------|------------|
| LLM hallucination | Evidence framework + Self-RAG + Corrective-RAG + NOT_FOUND policy |
| Cross-tenant data leak | Tenant ID in every query + application-level isolation + audit logs |
| Large document processing timeout | Async workers + chunked processing + progress tracking |
| OCR quality on scanned drawings | Gemini Vision primary + fallback cascade |
| Rule conflicts | Validation agent + priority ordering + conflict report |
| Performance at scale | Horizontal scaling + caching + read replicas + queue workers |

### 17.4 Future Enhancements (Post-Phase 1)

- [ ] On-premise deployment package
- [ ] Multi-language OCR and extraction
- [ ] Automatic schema suggestion from documents
- [ ] Advanced analytics dashboard
- [ ] Custom model fine-tuning per tenant
- [ ] API marketplace for pre-built industry schemas
- [ ] Digital signature integration for approvals
- [ ] Real-time collaboration on review

---

**End of Document**

This PRD is ready for vibe coding implementation. Feed this document into your AI coding assistant along with the starting command: **"Build the AKIP backend using the COMPLETE_PRD.md specifications."**
