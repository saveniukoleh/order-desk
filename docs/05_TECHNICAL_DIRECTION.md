# Order Desk — Technical Direction

**Version:** 2.0  
**Date:** 5 December 2026  
**Status:** Aligned with the approved local MVP baseline in Architecture Decisions v2.0

---

## 1. Purpose

This document defines the technical direction for Order Desk.

It translates the product requirements into a practical technical approach for building the synthetic-data prototype and functional MVP.

It covers:

- Application architecture.
- Frontend and backend technologies.
- Database and file storage.
- Document processing.
- Data provenance.
- API communication.
- Validation and approval.
- CSV export.
- Security and testing.
- Technical constraints and deferred capabilities.

The detailed architecture and implementation contracts are maintained in:

`docs/13_ARCHITECTURE_DECISIONS.md`

This document is a summary. The approved local contracts are in `docs/13_ARCHITECTURE_DECISIONS.md`. This summary must not contradict that document. Production infrastructure is not part of the local baseline.

---

## 2. Technical objectives

The initial application must demonstrate a complete order-processing workflow:

1. Receive a PDF or XLSX order document.
2. Store the original document.
3. Extract supported information.
4. Create a structured order draft.
5. Match customer and product identifiers.
6. Display extracted information for review.
7. Allow an employee to correct unresolved or incorrect values.
8. Validate the order.
9. Require explicit human approval.
10. Generate a demonstration CSV export.
11. Preserve processing and approval history.

The ERP remains the system of record.

Order Desk does not directly create or modify orders in an ERP.

The initial implementation must prioritize correctness, traceability, and predictable behavior over automation coverage.

---

## 3. Architecture approach

### 3.1 Modular monolith

The initial application will use a modular monolith architecture.

The frontend and backend are separate applications. The backend is one Django project and one deployable application, internally organised into clearly separated Django apps and business modules.

Backend modules have defined responsibilities and controlled dependencies. They are not independently deployed services.

The initial system consists of:

- Vue frontend.
- Django REST backend.
- PostgreSQL database.
- Document storage service.
- Document-processing modules.
- Validation and export services.

Microservices and distributed infrastructure are explicitly excluded from the initial implementation.

### 3.2 Backend ownership

The backend is the authoritative source for:

- Business entities.
- Order lifecycle.
- Document-processing state.
- Field provenance.
- Validation rules.
- Product matching.
- Approval eligibility.
- Export eligibility.
- Audit history.

The frontend must not independently decide whether an order is valid, approved, or exportable.

---

## 4. Technology stack

The approved local stack is:

| Component | Technology |
|---|---|
| Frontend | Vue 3 |
| Frontend language | TypeScript |
| Frontend tooling | Vite |
| Frontend routing | Vue Router |
| Shared frontend state | Pinia, when required |
| Backend | Python + Django |
| REST API | Django REST Framework |
| Database | PostgreSQL |
| ORM | Django ORM |
| Migrations | Django migrations |
| PDF extraction | Python PDF text-extraction library |
| XLSX processing | openpyxl |
| Backend testing | pytest / Django test utilities |
| Frontend testing | Vitest + Vue Test Utils |
| API style | Versioned REST |
| Initial file storage | Local filesystem behind a storage abstraction |

The exact library versions and package dependencies must be selected during the repository foundation phase and pinned in the project configuration.

### 4.1 Frontend principles

The frontend should:

- Use TypeScript for application data contracts.
- Communicate with the backend through the REST API.
- Separate API clients from UI components.
- Organize functionality by business feature.
- Keep business-critical validation on the backend.
- Display processing errors and unresolved fields clearly.
- Avoid unnecessary UI frameworks and dependencies.

### 4.2 Backend principles

The backend should:

- Keep business rules outside presentation-specific API code.
- Use Django models for persistent entities.
- Use serializers for API input and output validation.
- Use dedicated services for processing, validation, matching, and export.
- Enforce state transitions on the server.
- Record important business events.
- Use database transactions for critical operations where appropriate.

---

## 5. Data architecture

PostgreSQL is the proposed primary database.

The initial data model includes:

- Customer.
- ShipTo.
- Product.
- CustomerProductMapping.
- Order.
- OrderLine.
- Document.
- ProcessingAttempt.
- ProcessingError.
- AuditEvent.
- ExportRecord.

The implementation must also preserve field-level provenance.

### 5.1 Data integrity

The system must enforce:

- Valid customer and delivery-location relationships.
- Valid order and order-line relationships.
- Explicit product resolution.
- Valid numeric quantities.
- Supported units.
- Explicit approval.
- Export eligibility.
- Preservation of human-confirmed values.

Database constraints should be used where they provide reliable protection against invalid data.

Business rules that require contextual checks must also be enforced in backend services.

### 5.2 Field provenance

For every important order-header field and order-line field, the application must preserve:

- Current value, including an unresolved or empty state where applicable.
- Provenance category: `extracted`, `suggested`, or `human_confirmed`.
- Source document reference, where applicable.
- Processing attempt reference, where applicable.
- Original extracted value when normalization or correction changes it.
- Employee responsible for entering, correcting, or confirming the value, where applicable.
- Creation, modification, and confirmation timestamps.
- Previous values and their provenance through field-change or audit history.

A `suggested` value is not a `human_confirmed` value.

The database representation is `FieldValue`, `FieldValueHistory`, and `ExtractionCandidate`, defined in `docs/13_ARCHITECTURE_DECISIONS.md`, section 6.10.

Reprocessing must never silently overwrite human-confirmed values. New extraction results must remain available for comparison.

---

## 6. Document storage

The initial prototype uses local filesystem storage behind a dedicated storage abstraction.

Requirements:

- Original files are preserved.
- Files are not stored in the public frontend directory.
- Database records store file metadata and storage references.
- File access is mediated by the backend.
- File type and size are validated.
- File deletion follows explicit application rules.
- Processing attempts do not replace the original document.

The storage interface should allow a future object-storage implementation without changing order-processing business logic.

Object storage, cloud deployment, and customer-specific retention policies are deferred until deployment and pilot requirements are known.

---

## 7. Document processing

### 7.1 Initial supported formats

The initial prototype targets:

- Text-based PDF.
- XLSX.

The initial implementation will support explicitly defined synthetic document layouts.

It must not claim to support arbitrary customer documents.

Scanned PDFs and image-based documents are outside the initial deterministic extraction scope.

### 7.2 Processing pipeline

The processing pipeline consists of:

1. Upload validation.
2. Original document storage.
3. Processing attempt creation.
4. Text or spreadsheet extraction.
5. Field normalization.
6. Order-header identification.
7. Order-line identification.
8. Customer and product matching.
9. Provenance recording.
10. Validation.
11. Review presentation.

The pipeline must distinguish:

- Successful processing results.
- Non-blocking issues and unresolved or ambiguous values that require human review.
- Technical processing failures, recorded as structured `ProcessingError` records associated with a `ProcessingAttempt`.

A `ProcessingAttempt` uses one of these statuses: `running`, `succeeded`, `failed`, or `unsupported`.

Unresolved or ambiguous matching results are not technical processing errors.

### 7.3 PDF processing

PDF processing initially extracts embedded text.

The implementation should:

- Preserve the original PDF.
- Detect unsupported or empty text extraction.
- Normalize extracted text.
- Apply explicitly documented layout rules.
- Avoid inventing missing values.
- Preserve a reference to the source document.

Scanned-document OCR is deferred.

### 7.4 XLSX processing

XLSX processing initially uses deterministic workbook and cell parsing.

The implementation should:

- Identify supported worksheets.
- Read cell values without changing the original workbook.
- Handle empty and malformed rows.
- Apply documented header and line-item mapping.
- Preserve the source document reference.
- Report unsupported workbook structures.

The initial supported spreadsheet layout must be documented and covered by synthetic test fixtures.

### 7.5 Processing execution model

The initial prototype should use synchronous processing for small, explicitly supported documents.

This keeps infrastructure simple and makes the first end-to-end workflow easier to implement and debug.

The implementation must still:

- Record processing attempts.
- Capture expected processing failures.
- Avoid duplicate or inconsistent state changes.
- Preserve the original file.
- Allow a controlled retry.

File-size and processing-time limits must be defined before the upload workflow is considered complete.

Background workers and queues may be introduced if actual processing requirements justify them.

---

## 8. Matching architecture

Matching must be deterministic in the initial implementation.

### 8.1 Customer matching

The system resolves a customer only by one exact `customer_number` match. Name, address, and fuzzy similarity do not match a customer. An unknown customer stays unresolved. Review cannot create a customer. Catalogue rows come from synthetic seed data. The full rules are in `docs/13_ARCHITECTURE_DECISIONS.md`, section 6.12.

### 8.2 Product matching

The initial matching hierarchy is:

1. Exact internal product SKU.
2. Exact customer-specific product mapping.
3. Unresolved match requiring human review.

Fuzzy matching and AI-based suggestions are deferred.

A product description alone must not be treated as a confirmed product identity.

### 8.3 Delivery-location matching

Delivery locations must be resolved within the selected customer.

An unknown or ambiguous delivery location must be presented for review.

---

## 9. Validation and order lifecycle

The backend owns order validation and state transitions.

The system must distinguish:

- `draft`
- `processing`
- `needs_review`
- `ready_for_approval`
- `approved`
- `exported`
- `processing_failed`

The approved state machine is section 7 of `docs/13_ARCHITECTURE_DECISIONS.md`.

Validation must identify specific blocking issues.

An order cannot be approved while required fields are missing, invalid, or ambiguous.

Approval must be an explicit backend operation.

Export must independently verify approval and export eligibility.

---

## 10. API architecture

The frontend communicates with the backend through a versioned REST API.

Initial API base path:

`/api/v1/`

The API will expose resources for:

- Orders.
- Order lines.
- Customers.
- Products.
- Product mappings.
- Documents.
- Processing attempts.
- Validation.
- Approval.
- Audit history.
- CSV exports.

The API must provide consistent error responses and predictable data contracts.

The frontend must not depend on internal Django model structures.

Detailed endpoints and request/response contracts are maintained in `docs/13_ARCHITECTURE_DECISIONS.md`.

---

## 11. CSV export

CSV generation is implemented on the backend.

The initial prototype uses one documented demonstration format.

The export process must:

- Accept only approved orders.
- Revalidate export eligibility.
- Use deterministic column ordering.
- Apply explicit encoding and delimiter rules.
- Escape values correctly.
- Handle numeric and date formatting consistently.
- Record export history.

The demonstration CSV is not assumed to be compatible with a customer's ERP.

Customer-specific export mapping requires an agreed sample and explicit field specification.

Direct ERP integration is out of scope.

---

## 12. Authentication and access control

Authentication is required before shared, hosted, or real-customer-data use.

A local single-user prototype may temporarily operate without authentication only when it is not exposed to other users or networks.

The backend must own permission checks.

The architecture must support:

- Actor identification.
- Document access control.
- Approval permissions.
- Export permissions.
- Audit attribution.

The initial role model should remain minimal and must not introduce unnecessary permission complexity.

---

## 13. Security and privacy

The prototype uses synthetic data only.

Minimum requirements:

- No secrets committed to Git.
- Environment-based configuration.
- Private document storage.
- Backend-controlled file access.
- Upload validation.
- No raw document content in logs.
- No external AI processing of real customer content without explicit approval.
- No unauthenticated network exposure.
- Documented deletion behavior.

A separate security and data-protection review is required before processing real customer documents.

---

## 14. Testing strategy

Testing must accompany implementation.

### Backend

Test:

- Domain constraints.
- State transitions.
- Field provenance.
- Reprocessing behavior.
- Matching rules.
- Validation.
- Approval restrictions.
- Export restrictions.
- Document upload and access.
- API error handling.
- `ProcessingError` creation and association with `ProcessingAttempt`.
- Preservation of previous `ProcessingAttempt` and `ProcessingError` history after retries.

### Frontend

Test:

- Order workspace.
- Order detail.
- Editing.
- Validation warnings.
- Approval and export availability.
- Processing errors.
- API failure handling.

### Integration

Test the complete synthetic workflow:

Upload → Process → Review → Correct → Match → Validate → Approve → Export.

Also test failed extraction, ambiguous matching, invalid orders, and reprocessing after manual correction.

---

## 15. Deferred technical capabilities

The following are explicitly deferred:

- Microservices.
- Kubernetes.
- Message brokers.
- Distributed processing.
- Background job infrastructure.
- Direct ERP integration.
- Inbox monitoring.
- Multi-tenant SaaS architecture.
- Customer-facing portals.
- Mobile applications.
- General-purpose OCR.
- AI-driven autonomous order processing.
- Arbitrary document-layout recognition.
- Production cloud infrastructure.

These capabilities require evidence of customer need and a separate technical decision.

---

## 16. Relationship to other documents

| Document | Responsibility |
|---|---|
| `01_PRODUCT_BRIEF.md` | Product concept |
| `02_MVP_SCOPE.md` | MVP boundaries |
| `03_PRIMARY_WORKFLOW.md` | User workflow |
| `04_CUSTOMER_AND_MARKET_HYPOTHESES.md` | Market assumptions |
| `06_VALIDATION_PLAN.md` | Customer validation |
| `07_OPEN_DECISIONS.md` | Unresolved questions |
| `08_GLOSSARY.md` | Shared terminology |
| `09_AI_INSTRUCTIONS.md` | AI collaboration rules |
| `10_DEVELOPMENT_PLAN.md` | Strategic development roadmap |
| `11_CURSOR_TASK_PLAN.md` | Discovery and approval-gate tasks |
| `12_APPLICATION_DEVELOPMENT_PLAN.md` | Implementation sequence |
| `13_ARCHITECTURE_DECISIONS.md` | Technical architecture and contracts |

If this document and the architecture decision record disagree, implementation must stop until the discrepancy is resolved.

---

## 17. Current technical status

| Area | Status |
|---|---|
| Frontend direction | Approved for the local MVP: Vue 3, TypeScript, Vite |
| Backend direction | Approved for the local MVP: Django and Django REST Framework |
| Database | Approved for the local MVP: PostgreSQL |
| File storage | Approved for the local MVP: local filesystem behind a storage abstraction |
| Domain model | Defined in `docs/13_ARCHITECTURE_DECISIONS.md`, section 6.11 |
| State machine | Defined in `docs/13_ARCHITECTURE_DECISIONS.md`, section 7 |
| API contracts | Defined in `docs/13_ARCHITECTURE_DECISIONS.md`, section 8 |
| Document layouts | Defined in `docs/13_ARCHITECTURE_DECISIONS.md`, section 10 |
| CSV format | Defined in `docs/13_ARCHITECTURE_DECISIONS.md`, section 11 |
| Authentication | No login for the local prototype. Required before shared or hosted use |
| Production deployment | Not selected |
| Real customer data | Not authorised |
| External AI processing | Not authorised |

**Current status:** Technical direction matches the local MVP baseline approved in Architecture Decisions v2.0. Production architecture remains undecided. Phase 1 is complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. Phase 2 has started at subphase 2.1 only. That subphase is not accepted. Task 2.1.5 is blocked. Subphase 2.2 is not started.