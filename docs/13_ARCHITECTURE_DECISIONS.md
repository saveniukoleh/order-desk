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

- `docs/01_PRODUCT_BRIEF.md` — product vision and problem.
- `docs/02_MVP_SCOPE.md` — MVP boundaries.
- `docs/03_PRIMARY_WORKFLOW.md` — primary user workflow.
- `docs/05_TECHNICAL_DIRECTION.md` — initial technical direction.
- `docs/10_DEVELOPMENT_PLAN.md` — development strategy.
- `docs/11_CURSOR_TASK_PLAN.md` — implementation task structure.
- `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` — application implementation phases.
- `docs/13_ARCHITECTURE_DECISIONS.md` — approved technical architecture.

If a technical decision conflicts with a product requirement, the product requirement takes precedence.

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

Represents an uploaded source document.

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
- `processing_status`

The original file must remain available for inspection while the order is being reviewed.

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

Reprocessing creates a new attempt rather than erasing the previous attempt.

### 6.9 Field provenance

Every important order field and order-line field must preserve its origin.

Proposed provenance categories:

- `extracted` — obtained from a source document.
- `suggested` — proposed by a matching or assistance mechanism.
- `human_confirmed` — explicitly entered or confirmed by an employee.

The implementation may use dedicated field-value records or structured field metadata, depending on the final schema design.

Regardless of implementation, the following information must be recoverable:

- Current value.
- Origin of the value.
- Source document or processing attempt, when applicable.
- Whether a human changed or confirmed it.
- Who made the change.
- When the change occurred.

A later extraction must never silently overwrite a human-confirmed value.

### 6.10 AuditEvent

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

### 6.11 ExportRecord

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

Reprocessing must preserve:

- Original uploaded documents.
- Previous processing attempts.
- Human-confirmed values.
- Audit history.

New extraction results must be compared with existing values.

Conflicts must be presented for review rather than silently applied.

---

## 8. API architecture

The frontend communicates with the backend through versioned REST endpoints.

Proposed base path:

`/api/v1/`

### 8.1 Orders

Proposed endpoints:

- `GET /api/v1/orders/`
- `POST /api/v1/orders/`
- `GET /api/v1/orders/{id}/`
- `PATCH /api/v1/orders/{id}/`

### 8.2 Order lines

- `GET /api/v1/orders/{id}/lines/`
- `POST /api/v1/orders/{id}/lines/`
- `PATCH /api/v1/order-lines/{id}/`
- `DELETE /api/v1/order-lines/{id}/`

Deletion rules must preserve relevant audit history.

### 8.3 Documents

- `POST /api/v1/orders/{id}/documents/`
- `GET /api/v1/documents/{id}/`
- `GET /api/v1/documents/{id}/content/`
- `POST /api/v1/documents/{id}/process/`

Document access must be controlled by the backend.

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

Errors must be visible and actionable.

The architecture should distinguish:

- Upload errors.
- Unsupported file formats.
- Extraction errors.
- Matching errors.
- Validation errors.
- Approval errors.
- Export errors.
- Unexpected system errors.

Expected processing errors must be stored as structured records.

Logs should contain technical context needed for debugging without unnecessarily exposing customer or document data.

A failed processing attempt must not silently disappear or leave the order in an unclear state.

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