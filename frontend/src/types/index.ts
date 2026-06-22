/*
  FILE: frontend/src/types/index.ts
  PURPOSE: Central TypeScript type definitions for the entire AKIP frontend. Covers tenant, user/auth, project, knowledge base, document, schema, rules, mappings, output templates, jobs, extractions, evidence, audit logs, and API response wrappers.

  PRD SECTION: 12.1 Project Structure (types/), 5. Multi-Tenant Model & RBAC, 6. Backend Module Specifications

  WHAT TO BUILD:
    - Tenant and TenantSettings interfaces.
    - User, UserRole, LoginCredentials, AuthTokens interfaces.
    - Project, KnowledgeBase, Document interfaces with status unions.
    - Schema, SchemaField, FieldType, ValidationRule interfaces.
    - Rule, RuleCondition, RuleOperator, RuleAction interfaces.
    - Mapping, FieldMapping interfaces.
    - OutputTemplate, OutputFormat type.
    - Job, JobType, JobStatus, JobProgress, JobConfiguration interfaces.
    - Extraction, ExtractionStatus interfaces.
    - Evidence, EvidenceSource, EvidenceSnippet, BoundingBox interfaces.
    - AuditLog, AuditAction interfaces.
    - ApiResponse<T> and PaginationMeta wrappers; ApiError shape.
    - All types must be strictly typed; avoid `any`; use `unknown` where appropriate.

  KEY REQUIREMENTS:
    - Tenant isolation: Every top-level entity must include tenantId.
    - Auth: UserRole must match backend RBAC (superadmin, admin, editor, viewer).
    - Evidence: EvidenceSource.type is a discriminated union ("llm" | "regex" | "rule" | "human" | "hybrid").
    - JobStatus and DocumentStatus must include all backend-defined states.
    - All date fields should be ISO strings (string) for consistency.

  TYPES / INTERFACES:
    - See full list above; no external type dependencies.

  DEPENDENCIES:
    - None (pure TypeScript declarations)

  ACCEPTANCE CRITERIA:
    [ ] Every entity type includes tenantId where applicable.
    [ ] UserRole matches PRD RBAC table exactly.
    [ ] FieldType covers all schema builder types (string, number, boolean, date, datetime, enum, list, object, currency, percentage).
    [ ] RuleOperator covers all supported operators.
    [ ] OutputFormat covers json, csv, xlsx, xml, pdf, api.
    [ ] JobStatus and DocumentStatus cover all backend states.
    [ ] Evidence types support snippets with optional bounding boxes.
    [ ] ApiError includes code, message, and optional details map.
    [ ] No `any` types used; strict typing throughout.

  TODO: Replace all stub code below with full working implementation.
*/

// Tenant
export interface Tenant {
  id: string;
  name: string;
  slug: string;
  logoUrl?: string;
  settings: TenantSettings;
  createdAt: string;
  updatedAt: string;
}

export interface TenantSettings {
  defaultLanguage: string;
  timezone: string;
  extractionConfidenceThreshold: number;
  enableAutoApproval: boolean;
}

// User / Auth
export interface User {
  id: string;
  email: string;
  name: string;
  role: UserRole;
  tenantId: string;
  avatarUrl?: string;
  createdAt: string;
  updatedAt: string;
}

export type UserRole = "superadmin" | "admin" | "editor" | "viewer";

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface AuthTokens {
  accessToken: string;
  refreshToken: string;
  expiresAt: number;
}

// Project
export interface Project {
  id: string;
  name: string;
  description?: string;
  tenantId: string;
  createdBy: string;
  createdAt: string;
  updatedAt: string;
}

// Knowledge Base
export interface KnowledgeBase {
  id: string;
  name: string;
  description?: string;
  projectId: string;
  tenantId: string;
  documentCount: number;
  status: KnowledgeBaseStatus;
  createdAt: string;
  updatedAt: string;
}

export type KnowledgeBaseStatus = "active" | "indexing" | "error" | "archived";

// Document
export interface Document {
  id: string;
  name: string;
  fileType: string;
  fileSize: number;
  knowledgeBaseId: string;
  tenantId: string;
  status: DocumentStatus;
  pageCount?: number;
  uploadedBy: string;
  createdAt: string;
  updatedAt: string;
}

export type DocumentStatus = "uploaded" | "processing" | "indexed" | "failed" | "approved" | "rejected";

// Schema
export interface Schema {
  id: string;
  name: string;
  description?: string;
  projectId: string;
  tenantId: string;
  fields: SchemaField[];
  createdAt: string;
  updatedAt: string;
}

export interface SchemaField {
  id: string;
  name: string;
  type: FieldType;
  required: boolean;
  description?: string;
  validationRules?: ValidationRule[];
  order: number;
}

export type FieldType =
  | "string"
  | "number"
  | "boolean"
  | "date"
  | "datetime"
  | "enum"
  | "list"
  | "object"
  | "currency"
  | "percentage";

export interface ValidationRule {
  type: "min" | "max" | "regex" | "custom";
  value: string | number;
  message?: string;
}

// Rule
export interface Rule {
  id: string;
  name: string;
  description?: string;
  projectId: string;
  tenantId: string;
  conditions: RuleCondition[];
  actions: RuleAction[];
  isActive: boolean;
  createdAt: string;
  updatedAt: string;
}

export interface RuleCondition {
  id: string;
  field: string;
  operator: RuleOperator;
  value: unknown;
  logicalOperator?: "AND" | "OR";
}

export type RuleOperator =
  | "equals"
  | "not_equals"
  | "contains"
  | "starts_with"
  | "ends_with"
  | "greater_than"
  | "less_than"
  | "in"
  | "not_in"
  | "exists"
  | "matches_regex";

export interface RuleAction {
  id: string;
  type: "set_value" | "flag" | "reject" | "require_review" | "calculate";
  targetField?: string;
  parameters: Record<string, unknown>;
}

// Mapping
export interface Mapping {
  id: string;
  name: string;
  description?: string;
  projectId: string;
  tenantId: string;
  sourceFormat: string;
  targetSchemaId: string;
  mappings: FieldMapping[];
  isActive: boolean;
  createdAt: string;
  updatedAt: string;
}

export interface FieldMapping {
  id: string;
  sourcePath: string;
  targetFieldId: string;
  transformation?: string;
  required: boolean;
}

// Output Template
export interface OutputTemplate {
  id: string;
  name: string;
  description?: string;
  projectId: string;
  tenantId: string;
  format: OutputFormat;
  configuration: Record<string, unknown>;
  createdAt: string;
  updatedAt: string;
}

export type OutputFormat = "json" | "csv" | "xlsx" | "xml" | "pdf" | "api";

// Job
export interface Job {
  id: string;
  name: string;
  type: JobType;
  status: JobStatus;
  projectId: string;
  tenantId: string;
  configuration: JobConfiguration;
  progress: JobProgress;
  createdBy: string;
  createdAt: string;
  updatedAt: string;
  completedAt?: string;
}

export type JobType = "extraction" | "ingestion" | "export" | "reindex" | "validation";

export type JobStatus =
  | "pending"
  | "queued"
  | "running"
  | "paused"
  | "completed"
  | "failed"
  | "cancelled"
  | "awaiting_review";

export interface JobProgress {
  current: number;
  total: number;
  percentage: number;
  stage: string;
  message?: string;
}

export interface JobConfiguration {
  knowledgeBaseIds?: string[];
  documentIds?: string[];
  schemaId?: string;
  mappingId?: string;
  outputTemplateId?: string;
  ruleIds?: string[];
  options?: Record<string, unknown>;
}

// Extraction
export interface Extraction {
  id: string;
  jobId: string;
  documentId: string;
  schemaId: string;
  tenantId: string;
  data: Record<string, unknown>;
  confidence: number;
  status: ExtractionStatus;
  reviewedBy?: string;
  reviewedAt?: string;
  corrections?: Record<string, unknown>;
  createdAt: string;
  updatedAt: string;
}

export type ExtractionStatus = "pending" | "confirmed" | "corrected" | "rejected";

// Evidence
export interface Evidence {
  id: string;
  extractionId: string;
  fieldId: string;
  documentId: string;
  value: string;
  confidence: number;
  source: EvidenceSource;
  snippets: EvidenceSnippet[];
  alternatives?: string[];
  createdAt: string;
}

export interface EvidenceSource {
  type: "llm" | "regex" | "rule" | "human" | "hybrid";
  modelName?: string;
  ruleId?: string;
}

export interface EvidenceSnippet {
  id: string;
  text: string;
  pageNumber?: number;
  boundingBox?: BoundingBox;
}

export interface BoundingBox {
  x: number;
  y: number;
  width: number;
  height: number;
}

// Audit Log
export interface AuditLog {
  id: string;
  tenantId: string;
  userId?: string;
  action: AuditAction;
  entityType: string;
  entityId: string;
  metadata: Record<string, unknown>;
  ipAddress?: string;
  userAgent?: string;
  createdAt: string;
}

export type AuditAction =
  | "create"
  | "update"
  | "delete"
  | "login"
  | "logout"
  | "export"
  | "approve"
  | "reject"
  | "run_job"
  | "cancel_job"
  | "upload"
  | "download";

// API Response wrappers
export interface ApiResponse<T> {
  data: T;
  meta?: PaginationMeta;
}

export interface PaginationMeta {
  page: number;
  pageSize: number;
  total: number;
  totalPages: number;
}

export interface ApiError {
  code: string;
  message: string;
  details?: Record<string, string[]>;
}
