# Order Desk — Architecture Decisions

**Version:** 1.0  
**Date:** 5 December 2026  
**Status:** Proposed — pending Product Owner approval  
**Document type:** Technical architecture baseline

---

## 1. Purpose

This document defines the proposed technical architecture for Order Desk.

Its purpose is to turn the product requirements and application development plan into concrete, implementable technical decisions.

It defines:

- Frontend and backend technologies.
- Application structure and boundaries.
- Database and file storage.
- Core domain entities.
- Order and document lifecycle.
- Field provenance and audit history.
- API conventions.
- Document extraction architecture.
- Validation and CSV export.
- Security and testing requirements.

This document must be approved by the Product Owner before implementation begins.

### 1.1 Source of truth

The following documents define the project:

- `docs/01_PRODUCT_BRIEF.md` — product vision and problem hypothesis.
- `docs/02_MVP_SCOPE.md` — MVP boundaries and release conditions.
- `docs/03_PRIMARY_WORKFLOW.md` — proposed primary user workflow and business rules.
- `docs/05_TECHNICAL_DIRECTION.md` — provisional technical direction and constraints.
- `docs/10_DEVELOPMENT_PLAN.md` — strategic development roadmap and approval gates.
- `docs/11_CURSOR_TASK_PLAN.md` — customer discovery, validation, and product decision tasks.
- `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` — proposed application implementation phases and acceptance criteria.
- `docs/13_ARCHITECTURE_DECISIONS.md` — proposed architecture and technical contracts, pending explicit Product Owner approval.

This document describes a proposed architecture. It does not become an approved technical baseline until the Product Owner explicitly approves it after completion of Phase 0.

If a technical decision conflicts with a product requirement, the product requirement takes precedence.

If two documents conflict, implementation of the affected functionality must stop until the conflict is resolved and the relevant documents are updated.

---

## 2. Architecture principles

The architecture must follow these principles:

1. **Modular monolith first.** No microservices or distributed infrastructure for the initial product.
2. **Frontend and backend separation.** The frontend communicates with the backend through a documented API.
3. **PostgreSQL as the primary data store.** Business data and workflow state must be persistent.
4. **Original documents are preserved.** Processing must not destroy or replace the original uploaded file.
5. **Human approval is mandatory.** Automated extraction cannot approve or export an order.
6. **Explicit data provenance.** Extracted, suggested, and human-confirmed values must remain distinguishable.
7. **Deterministic processing first.** Prefer predictable parsing and matching before introducing AI.
8. **No silent data correction.** Missing or ambiguous information must be visible to the employee.
9. **Test alongside implementation.** Business rules and critical transitions must have automated tests.
10. **Minimum operational complexity.** Avoid infrastructure that is not necessary for the current delivery stage.

---

## 3. Proposed technology stack

### 3.1 Frontend

**Proposed decision: Vue 3 + TypeScript + Vite.**

| Area | Technology |
|---|---|
| Framework | Vue 3 |
| Language | TypeScript |
| Build tool | Vite |
| API communication | Fetch API or a lightweight HTTP client |
| Routing | Vue Router |
| State management | Pinia, only where shared state is needed |
| Styling | CSS / scoped CSS |
| Testing | Vitest |
| Component testing | Vue Test Utils |

Rationale:

- Vue 3 and TypeScript are suitable for a structured business application.
- The stack is familiar and reduces implementation risk.
- Vite provides a lightweight development and build environment.
- Pinia should be introduced only when application state requires it.
- The application should avoid unnecessary UI frameworks and dependencies.

The interface must be designed around the order review workflow rather than a generic dashboard template.

### 3.2 Backend

**Proposed decision: Python + Django + Django REST Framework.**

| Area | Technology |
|---|---|
| Language | Python |
| Framework | Django |
| API | Django REST Framework |
| ORM | Django ORM |
| Migrations | Django migrations |
| Validation | Django serializers and domain-level validation |
| Testing | pytest / Django test utilities |

Rationale:

- Django provides a mature data model, migrations, authentication and permission foundations.
- Django REST Framework provides a structured API layer.
- Python has a suitable ecosystem for PDF, XLSX and document processing.
- The user has previous experience with Python and Django.
- The initial application does not require a separate microservice architecture.

The backend owns business rules and workflow transitions. Frontend validation is useful for usability but cannot replace backend validation.

### 3.3 Database

**Proposed decision: PostgreSQL.**

PostgreSQL stores:

- Customers.
- Delivery locations.
- Product catalogue.
- Customer-specific product mappings.
- Orders and order lines.
- Uploaded document metadata.
- Processing attempts and errors.
- Field provenance.
- Audit events.
- Approval and export records.

The database must use migrations. Schema changes must not rely on manual production database edits.

### 3.4 File storage

**Proposed initial decision: local filesystem storage behind a storage abstraction.**

For the synthetic-data prototype:

- Uploaded documents are stored outside the public frontend directory.
- The database stores file metadata and a storage reference.
- The backend controls document access.
- Original files are preserved.
- File storage operations are isolated behind a storage service.

Object storage may be introduced later if deployment or pilot requirements justify it.

The application must not assume that local filesystem storage is suitable for a hosted customer pilot.

### 3.5 Deployment

No production deployment platform is selected at this stage.

The initial implementation should support local development with clearly documented configuration.

Deployment decisions must be made before customer data is introduced.

---

## 4. High-level application architecture

The application consists of the following logical components:

1. **Vue frontend**
   - Order workspace.
   - Order details.
   - Document upload.
   - Source document preview.
   - Review and correction.
   - Validation warnings.
   - Approval.
   - CSV export.

2. **Django REST API**
   - API endpoints.
   - Request validation.
   - Authentication and permissions.
   - Business workflow orchestration.

3. **Domain services**
   - Order lifecycle.
   - Field provenance.
   - Validation.
   - Customer and product matching.
   - Document processing.
   - CSV generation.

4. **PostgreSQL**
   - Persistent business data.
   - Workflow state.
   - Audit history.

5. **Document storage**
   - Original PDF/XLSX files.
   - Storage metadata.

### 4.1 Architectural boundary

The frontend must not implement authoritative business rules.

The backend is responsible for:

- Whether an order can be approved.
- Whether an order can be exported.
- Whether a value is valid.
- Whether a state transition is allowed.
- Whether a user has permission to perform an action.
- Whether an extracted value can replace an existing value.

The frontend displays backend state and helps the employee resolve issues.

---

## 5. Proposed repository structure

The exact structure may be adjusted during Phase 0, but the initial target is:

```text
order-desk/
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   ├── features/
│   │   │   ├── orders/
│   │   │   ├── documents/
│   │   │   ├── review/
│   │   │   └── export/
│   │   ├── layouts/
│   │   ├── router/
│   │   ├── stores/
│   │   ├── types/
│   │   └── views/
│   └── tests/
│
├── backend/
│   ├── config/
│   ├── apps/
│   │   ├── customers/
│   │   ├── catalogue/
│   │   ├── orders/
│   │   ├── documents/
│   │   ├── processing/
│   │   ├── audit/
│   │   └── exports/
│   ├── services/
│   └── tests/
│
├── storage/
│   └── .gitkeep
│
├── docs/
├── .gitignore
└── README.md
```

This is a logical target, not a requirement to create every directory immediately.

Directories and modules should be introduced when their corresponding development phase begins.

---

## 6. Core domain model

The following entities represent the proposed initial data model.

### 6.1 Customer

Represents a business customer placing orders.

Proposed fields:

- `id`
- `customer_number`
- `name`
- `status`
- `created_at`
- `updated_at`

### 6.2 ShipTo

Represents a delivery location associated with a customer.

Proposed fields:

- `id`
- `customer_id`
- `code`
- `name`
- `address`
- `status`

A customer may have multiple delivery locations.

### 6.3 Product

Represents an internal product catalogue entry.

Proposed fields:

- `id`
- `sku`
- `name`
- `base_unit`
- `status`

### 6.4 CustomerProductMapping

Connects a customer's product identifier to an internal product.

Proposed fields:

- `id`
- `customer_id`
- `customer_product_code`
- `product_id`
- `description`
- `status`

A mapping must not be treated as confirmed if it is ambiguous or unverified.

### 6.5 Order

Represents an incoming customer order.

Proposed fields:

- `id`
- `order_number`
- `customer_id`
- `ship_to_id`
- `customer_reference`
- `order_date`
- `requested_delivery_date`
- `status`
- `created_at`
- `updated_at`
- `approved_at`
- `approved_by`

Dates and references may be absent or unresolved. They must not be invented.

### 6.6 OrderLine

Represents one product line in an order.

Proposed fields:

- `id`
- `order_id`
- `line_number`
- `source_product_code`
- `product_id`
- `description`
- `quantity`
- `unit`
- `unit_price`
- `status`

Quantity, unit, product and price must be validated according to the approved business rules.

### 6.7 Document

Represents an uploaded source document associated with an order.

Proposed fields:

- `id`
- `order_id`
- `original_filename`
- `file_type`
- `file_size`
- `storage_key`
- `checksum`
- `uploaded_at`
- `uploaded_by`
- `status`
- `created_at`
- `updated_at`

The original file must remain preserved and available for inspection while the associated order is being reviewed, subject to applicable deletion and retention rules.

#### Document lifecycle

Proposed document statuses:

| Status | Meaning |
|---|---|
| `uploaded` | The original file has been successfully received and stored. |
| `processing` | A processing attempt is currently running for this document. |
| `processed` | A processing attempt completed successfully and produced extraction results. |
| `processing_failed` | The latest processing attempt failed due to a technical or unexpected processing error. |
| `unsupported` | The file was received, but its content or layout cannot be processed by the currently supported deterministic pipeline. |
| `deleted` | The document has been explicitly deleted according to the applicable deletion rules. |

#### Proposed transitions

| Current status | Allowed next status | Condition |
|---|---|---|
| `uploaded` | `processing` | Processing is started. |
| `processing` | `processed` | Processing completes successfully. |
| `processing` | `processing_failed` | A technical or unexpected processing error occurs. |
| `processing` | `unsupported` | The content or layout is not supported by the current pipeline. |
| `processing_failed` | `processing` | A new processing attempt is started. |
| `processed` | `processing` | An authorised reprocessing attempt is started. |
| `unsupported` | `processing` | An authorised attempt is started after the processing capability or configuration changes. |
| Any non-deleted status | `deleted` | An authorised deletion operation is completed. |

#### Lifecycle rules

- `uploaded` means the file has been stored successfully; it does not mean that an order has been extracted or validated.
- `processed` means document processing completed successfully. It does not mean that all order fields are correct or that the order is ready for approval.
- `processing_failed` represents a processing failure, not an order failure.
- `unsupported` represents a known format, content, or layout limitation rather than an unexpected technical failure.
- A document may have multiple processing attempts over its lifetime.
- Reprocessing must create a new `ProcessingAttempt` and preserve previous attempts.
- The document's status represents its current processing lifecycle state, not the lifecycle state of the associated order.
- Document deletion must follow explicit authorisation and must not silently erase required audit history.

### 6.8 ProcessingAttempt

Represents one attempt to process a document.

Proposed fields:

- `id`
- `document_id`
- `started_at`
- `completed_at`
- `status`
- `processor_version`
- `error_summary`

Proposed processing-attempt statuses:

- `running`
- `succeeded`
- `failed`
- `unsupported`

Each attempt is an independent historical record. A new attempt must not overwrite or erase previous attempts.

The attempt status describes the outcome of that particular attempt. The associated Document status describes the document's current processing state.

Only the remaining ProcessingError details must be finalized in the Phase 0 data contract: stable error codes and categories where not already specified, retry policy, and any remaining error metadata constraints.

### 6.9 ProcessingError

Represents a structured error produced during a document processing attempt.

A ProcessingAttempt may have zero, one, or multiple associated ProcessingError records.

Proposed fields:

- `id`
- `processing_attempt_id`
- `category`
- `code`
- `message`
- `stage`
- `retryable`
- `created_at`
- `metadata`

Field definitions:

- `category` identifies the general type of processing error, such as `unsupported_document`, `document_reading`, `extraction`, `normalization`, or `internal`. A technical failure inside the matching pipeline may also be recorded as a processing error. An unresolved or ambiguous customer or product match is not a processing error.
- `code` is a stable machine-readable identifier for the specific error.
- `message` is a safe, human-readable explanation suitable for displaying to the operator.
- `stage` identifies the processing pipeline stage where the error occurred.
- `retryable` indicates whether retrying the processing attempt may reasonably resolve the error.
- `metadata` contains limited structured diagnostic context and must not contain unnecessary raw document content or sensitive information.

ProcessingError records are immutable historical records. A new processing attempt creates new error records rather than modifying errors from previous attempts.

The ProcessingAttempt remains the authoritative record of the overall attempt outcome (`succeeded`, `failed`, or `unsupported`). ProcessingError records explain individual errors within that attempt.

An unsupported document must be represented by the `unsupported` ProcessingAttempt outcome and an appropriate structured error where applicable. A technical processing failure must use the `failed` outcome and an appropriate structured error.

Non-blocking validation warnings and unresolved order fields are not ProcessingErrors. They belong to the order validation and review model.

The exact error codes, categories, response representation, and retry policy must be finalized in the Phase 0 technical contracts.

### 6.10 Field provenance

Every important order header field and order-line field must preserve its origin and change history.

The system uses the following provenance categories:

- `extracted` — a value obtained from a source document by the processing pipeline.
- `suggested` — a value proposed by a system mechanism, such as customer or product matching, but not yet confirmed by an employee.
- `human_confirmed` — a value explicitly entered, corrected, or confirmed by an employee.

These categories describe the origin and confirmation state of a value. They must not be mixed with processing operations or technical metadata.

The following are metadata or processing details, not additional provenance categories:

- Source document and source location.
- Processing attempt that produced the value.
- Normalization or transformation applied to the extracted value.
- Employee responsible for a correction or confirmation.
- Timestamps and change history.

For each important field, the system must be able to recover:

- The current value, including an explicit unresolved or empty state where applicable.
- Its current provenance category.
- The source document and processing attempt, when applicable.
- The original extracted value when normalization or correction changes its representation.
- The employee who entered, corrected, or confirmed the value, when applicable.
- When the value was created, changed, or confirmed.
- Previous values and their provenance through the audit or field-change history.

A suggested value must not be treated as confirmed merely because the system selected it as the best candidate.

A human-confirmed value must remain distinguishable from extracted and suggested values, even when it happens to equal the extracted value.

The logical data contract must be consistent across order header fields and order-line fields. The exact database representation, including whether field metadata and value history use dedicated records or structured metadata, must be finalized in the Phase 0 data contract.

A later processing attempt must never silently overwrite a human-confirmed value. New extraction results must be preserved as new candidates or processing results and made available for comparison and review.

The backend is responsible for enforcing these rules.

### 6.11 AuditEvent

Represents a significant action in the system.

Examples:

- Document uploaded.
- Document processing started.
- Extraction completed.
- Field corrected.
- Product mapping changed.
- Order approved.
- CSV exported.
- Document deleted.

Proposed fields:

- `id`
- `entity_type`
- `entity_id`
- `event_type`
- `actor_id`
- `created_at`
- `metadata`

Audit metadata must not contain unnecessary raw document content or sensitive information.

### 6.12 ExportRecord

Represents a generated CSV export.

Proposed fields:

- `id`
- `order_id`
- `export_format`
- `created_at`
- `created_by`
- `file_reference`
- `status`

An export record must identify which order was exported and when.

---

## 7. Order lifecycle and state machine

The backend owns the order lifecycle.

Proposed initial states:

- `draft`
- `processing`
- `needs_review`
- `ready_for_approval`
- `approved`
- `exported`
- `processing_failed`

The final transition rules must be documented and tested before implementation.

### 7.1 Core transition rules

- A newly created order begins as `draft`.
- Document processing may move an order into `processing`.
- Successful extraction does not automatically make an order ready for approval.
- Unresolved or invalid fields keep the order in `needs_review`.
- Only an order that passes all required validations can enter `ready_for_approval`.
- Approval requires an explicit user action.
- Only an approved order may be exported.
- Exporting does not erase approval history.
- A processing failure must remain visible and recoverable.

### 7.2 Reprocessing

Reprocessing creates a new ProcessingAttempt. Previous attempts and their results must remain available for audit and comparison.

Reprocessing must preserve:

- Original uploaded documents.
- Previous processing attempts and their outcomes.
- Existing human-confirmed values.
- Field-change and audit history.
- Existing order approval and export history.

New extraction results must not silently replace current field values.

For each field:

- If the current value is `human_confirmed`, it must remain unchanged by automated reprocessing.
- If a new extraction result differs from the current value, the difference must be preserved and made visible for review.
- If a new suggestion differs from the current value, it must remain a suggestion until explicitly confirmed by an employee.
- If a field has no current value, a new extraction result may be proposed as `extracted`, subject to the normal validation and review process.
- Reprocessing must not automatically approve an order or make it eligible for export.

The system must preserve enough information to compare the current field value with new extraction results and identify which processing attempt produced each result.

The backend must enforce these rules. Exact conflict-resolution behavior and the database representation of field candidates and history must be finalized in the Phase 0 data contract.

---

## 8. API architecture

The frontend communicates with the backend through versioned REST endpoints.

Proposed base path:

`/api/v1/`

### 8.1 Orders and order intake

Proposed endpoints:

- `GET /api/v1/orders/`
- `GET /api/v1/orders/{id}/`
- `PATCH /api/v1/orders/{id}/`
- `POST /api/v1/orders/intake/`

The initial MVP uses upload-first intake.

`POST /api/v1/orders/intake/` is the single entry point for creating an order from an uploaded document.

The endpoint must:

- Accept a PDF or XLSX file using `multipart/form-data`.
- Validate the uploaded file type and size.
- Store the original file.
- Create a new `Order` with initial status `draft`.
- Create a linked `Document` record referencing the new order.
- Start document processing and create a corresponding `ProcessingAttempt`, according to the agreed processing execution model.
- Return identifiers and current statuses for the created records.

The database records for the Order, Document, and initial ProcessingAttempt must be created consistently. File storage failures must be handled through explicit cleanup or recovery behavior because external file storage is not part of the database transaction.

The initial MVP does not require the employee to create an Order before uploading a document.

A separate order-creation endpoint is not required for the initial upload-first workflow. It may be introduced later only if a validated use case requires manual order creation without document intake.

The exact request fields, response schema, validation errors, and failure behavior must be defined in the Phase 0 API contract.

### 8.2 Order lines

- `GET /api/v1/orders/{id}/lines/`
- `POST /api/v1/orders/{id}/lines/`
- `PATCH /api/v1/order-lines/{id}/`
- `DELETE /api/v1/order-lines/{id}/`

Deletion rules must preserve relevant audit history.

### 8.3 Documents

Proposed endpoints:

- `GET /api/v1/documents/{id}/`
- `GET /api/v1/documents/{id}/content/`
- `POST /api/v1/documents/{id}/process/`

Document upload and initial record creation are handled exclusively through `POST /api/v1/orders/intake/` in the initial MVP.

The processing endpoint starts an authorised new processing attempt for an existing Document. It must not create a new Order or Document.

Every processing retry creates a new `ProcessingAttempt` and preserves previous attempts and their results.

Document access must be controlled by the backend. The original file must not be publicly accessible through a direct storage URL.

### 8.4 Catalogue and mappings

- `GET /api/v1/products/`
- `POST /api/v1/products/import/`
- `GET /api/v1/customers/`
- `GET /api/v1/customers/{id}/product-mappings/`
- `POST /api/v1/customer-product-mappings/`

### 8.5 Validation and approval

- `POST /api/v1/orders/{id}/validate/`
- `POST /api/v1/orders/{id}/approve/`
- `GET /api/v1/orders/{id}/history/`

Approval must not be implemented as a generic status update.

### 8.6 Export

- `POST /api/v1/orders/{id}/export/`
- `GET /api/v1/orders/{id}/exports/`
- `GET /api/v1/exports/{id}/download/`

The backend must independently verify export eligibility.

### 8.7 API response conventions

Responses must be consistent and predictable.

Validation errors should identify:

- The affected field.
- The reason it is invalid.
- What action is required, where possible.

The API must not expose internal stack traces or sensitive implementation details.

---

## 9. Document processing architecture

### 9.1 Initial supported formats

The initial prototype targets:

- Text-based PDF documents.
- XLSX spreadsheets.

Scanned PDFs and image-based documents are not guaranteed to be supported by the deterministic extraction stage.

OCR is a separate future capability.

### 9.2 Processing pipeline

The proposed pipeline:

1. Receive uploaded document.
2. Validate file type and size.
3. Store original document.
4. Create a processing attempt.
5. Extract text or spreadsheet cell data.
6. Normalize extracted content.
7. Identify potential order header fields.
8. Identify potential order lines.
9. Match customer and product identifiers where possible.
10. Record extraction results and provenance.
11. Run validation.
12. Present the result for human review.

Each step should produce an explicit result or error.

### 9.3 Deterministic extraction

Initial extraction should rely on:

- PDF text extraction.
- XLSX workbook and cell parsing.
- Known synthetic document layouts.
- Explicit field normalization rules.
- Exact identifier matching.

The implementation must not pretend to support arbitrary document layouts.

### 9.4 AI and OCR

AI and OCR are not required for the initial deterministic prototype.

They may be evaluated only after:

- Representative documents are available.
- Expected extraction results are documented.
- Accuracy can be measured.
- Data handling and external processing are approved.
- Human review remains mandatory.

No real customer documents may be sent to an external AI provider without explicit approval and an appropriate data-protection arrangement.

---

## 10. Validation architecture

Validation must be implemented in the backend as reusable domain logic.

The initial validation categories are:

### 10.1 Order-level validation

- Customer is identified.
- Required customer reference is present, if required by the agreed format.
- Delivery location is resolved, if required.
- Required dates are valid.
- Order state allows the requested action.

### 10.2 Order-line validation

- Product is resolved.
- Quantity is present and valid.
- Unit is present and supported.
- Required price information is valid, if required by the agreed export contract.
- No unresolved ambiguity remains.

The exact mandatory fields must be finalized in the approved field contract.

### 10.3 Validation result

Validation should return structured issues rather than a single boolean.

Each issue should contain:

- Field or entity reference.
- Severity.
- Error code.
- Human-readable message.
- Resolution requirement.

An order cannot be approved while blocking validation issues remain.

---

## 11. CSV export architecture

CSV export is a backend responsibility.

The initial prototype uses one explicitly documented demo CSV format.

The export service must:

- Accept only approved orders.
- Validate export eligibility again.
- Use deterministic field ordering.
- Apply a documented encoding and delimiter.
- Handle escaping correctly.
- Preserve numeric values consistently.
- Record export history.
- Avoid duplicate or accidental exports where relevant.

The initial demo format is not a promise of compatibility with any customer's ERP.

Customer-specific CSV mapping must be based on an agreed sample and field specification.

Direct ERP integration is out of scope.

---

## 12. Authentication and permissions

Authentication is required before the application is shared, hosted or used with real customer data.

A local single-user prototype may temporarily operate without authentication only if it is not exposed to a network or shared environment.

The architecture must support:

- Identifying the current actor.
- Associating important actions with that actor.
- Restricting document access.
- Restricting approval and export actions.
- Enforcing backend permissions.

The initial role model should remain minimal.

A possible starting point:

- `operator` — uploads, reviews and corrects orders.
- `approver` — approves orders and may export them.
- `admin` — manages users and configuration.

Whether these roles need to be separate for the first functional MVP remains a Product Owner decision.

---

## 13. Security and data protection

The initial prototype must follow these minimum requirements:

- Synthetic data only.
- No secrets committed to Git.
- Environment-based configuration for secrets.
- Uploaded files stored outside the public frontend directory.
- Backend-controlled document access.
- File type and size validation.
- No raw document content in application logs.
- No unauthorised external AI processing.
- No unauthenticated network exposure.
- Explicit deletion behavior.
- Documented retention assumptions before pilot use.

A production security and data-protection review is required before processing real customer documents.

---

## 14. Error handling and observability

Errors must be visible, structured, and actionable.

The architecture must distinguish between:

- Upload and file-validation errors.
- Unsupported document formats, content, or layouts.
- Document-reading and extraction errors.
- Normalization errors.
- Customer or product matching errors.
- Order validation issues.
- Approval errors.
- Export errors.
- Unexpected internal system errors.

Processing errors must be recorded as structured `ProcessingError` records associated with the relevant `ProcessingAttempt`, as defined in Section 6.9.

Each ProcessingError must provide a stable error code, category, processing stage, safe human-readable message, retryability information, and limited diagnostic metadata.

The `ProcessingAttempt` records the overall outcome of an individual processing run. Its associated ProcessingError records explain the errors that occurred during that run.

Order validation issues and unresolved fields must remain separate from ProcessingError records. A missing or ambiguous product match, for example, may require human review without representing a technical processing failure.

Logs must contain sufficient technical context for debugging without unnecessarily exposing customer data, original document content, credentials, or other sensitive information.

A failed or unsupported processing attempt must remain visible in the processing history. Retrying must create a new ProcessingAttempt and preserve all previous attempts and their associated errors.

Error handling and retry behavior must be enforced by the backend.

---

## 15. Testing architecture

Testing must be introduced alongside implementation.

### 15.1 Backend tests

Required areas:

- Domain model constraints.
- State transitions.
- Field provenance.
- Reprocessing behavior.
- Customer and product matching.
- Validation rules.
- Approval restrictions.
- CSV export eligibility.
- Document upload restrictions.
- API permissions.

### 15.2 Frontend tests

Required areas:

- Order list rendering.
- Order detail rendering.
- Editing behavior.
- Validation warnings.
- Approval availability.
- Export availability.
- API error handling.

### 15.3 Integration tests

At minimum, test:

1. Upload a supported synthetic PDF.
2. Process the document.
3. Review extracted values.
4. Correct an unresolved field.
5. Confirm product mappings.
6. Validate the order.
7. Approve the order.
8. Export the CSV.
9. Verify the export record.

Also test failure cases and reprocessing without overwriting human corrections.

---

## 16. Explicitly excluded architecture

The initial architecture does not include:

- Microservices.
- Kubernetes.
- Message brokers.
- Distributed processing infrastructure.
- Direct ERP integration.
- Inbox monitoring.
- Customer-facing portals.
- Multi-tenant SaaS architecture.
- Mobile applications.
- AI agents making autonomous order decisions.
- Automatic order approval.
- Broad OCR support.
- Arbitrary document-layout recognition.

These capabilities may be reconsidered when validated customer requirements justify them.

---

## 17. Proposed decisions and approval status

| Decision | Proposed choice | Status |
|---|---|---|
| Frontend | Vue 3 + TypeScript + Vite | Pending PO approval |
| Backend | Python + Django + DRF | Pending PO approval |
| Database | PostgreSQL | Pending PO approval |
| Architecture | Modular monolith | Pending PO approval |
| API | Versioned REST API | Pending PO approval |
| File storage | Local storage abstraction initially | Pending PO approval |
| Extraction | Deterministic PDF/XLSX first | Pending PO approval |
| Processing | Synchronous initially | Pending PO approval |
| Authentication | Required before shared/hosted use | Pending PO approval |
| Export | Backend-generated demo CSV | Pending PO approval |
| AI/OCR | Deferred pending evidence and approval | Pending PO approval |

No proposed decision should be treated as approved until the Product Owner explicitly accepts it.

---

## 18. Open decisions before implementation

The following items must be resolved during Application Development Plan Phase 0:

1. Confirm the proposed frontend and backend stack.
2. Confirm whether Django REST Framework is the preferred backend.
3. Confirm PostgreSQL for persistent storage.
4. Agree on the initial domain model and mandatory fields.
5. Agree on the order and document state machines.
6. Agree on field provenance representation.
7. Agree on the initial API contracts.
8. Define the supported synthetic PDF/XLSX layouts.
9. Define the demo CSV contract.
10. Decide the minimum authentication requirement for the first runnable version.

These decisions must be reflected in the relevant product and technical documents before implementation starts.

---

## 19. Definition of architecture readiness

Architecture is considered ready for implementation when:

- The Product Owner has approved the technology stack.
- Core domain entities and relationships are agreed.
- Mandatory order fields are documented.
- Order and document state transitions are explicit.
- Field provenance and correction preservation are defined.
- API contracts are sufficiently clear for vertical-slice implementation.
- Document extraction and export boundaries are defined.
- Security assumptions are documented.
- The implementation plan and task plan are consistent with this document.

**Current status:** Proposed architecture. Implementation approval pending Product Owner review.