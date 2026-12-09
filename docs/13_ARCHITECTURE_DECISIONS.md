# Order Desk — Architecture Decisions

**Version:** 2.0  
**Date:** 5 December 2026  
**Status:** Approved for the local synthetic-data MVP  
**Document type:** Technical architecture baseline and implementation contracts

---

## 1. Purpose

This document is the approved technical baseline and the behavioural contract for the local synthetic-data MVP.

It applies to local development with synthetic data. Production architecture, hosting, and infrastructure are separate future decisions. Django is the approved backend. FastAPI is not under consideration.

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

The Product Owner approved this local baseline before application code starts. A different production architecture requires a new decision.

### 1.1 Source of truth

The following documents define the project:

- `docs/01_PRODUCT_BRIEF.md` — product vision and problem hypothesis.
- `docs/02_MVP_SCOPE.md` — MVP boundaries and release conditions.
- `docs/03_PRIMARY_WORKFLOW.md` — user workflow. Lifecycle tables and field rules in this document are authoritative where they specify behaviour.
- `docs/05_TECHNICAL_DIRECTION.md` — technical summary. It must not contradict this document.
- `docs/10_DEVELOPMENT_PLAN.md` — strategic roadmap and approval gates. It is not the coding task list.
- `docs/11_CURSOR_TASK_PLAN.md` — customer discovery and product-approval tasks. It is not the coding task list.
- `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` — implementation sequence and task status.
- `docs/13_ARCHITECTURE_DECISIONS.md` — approved local technical baseline, field dictionary, lifecycles, provenance, API, fixtures, and demonstration CSV.

The local baseline in this document is approved. It does not approve production deployment or real customer data.

If a technical decision conflicts with a product requirement, stop and align the documents before implementing that behaviour.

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

## 3. Technology stack

### 3.1 Frontend

**Approved for the local MVP: Vue 3 + TypeScript + Vite.**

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

**Approved for the local MVP: Python + Django + Django REST Framework.**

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

**Approved for the local MVP: PostgreSQL.**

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

The local application uses Django's built-in PostgreSQL backend and Django migrations. The database name, user, password, host, and port come from the environment. Production database hosting is not selected. Subphase 2.1 configured that local connection and is not accepted. Task 2.1.5, applying and rolling back migrations, is blocked until a dedicated local database is available.

### 3.4 File storage

**Approved for the local MVP: local filesystem storage behind a storage abstraction.**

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

## 5. Repository structure

The exact structure may be adjusted when the phase that creates those directories begins. The initial target is:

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

### 5.1 Foundation created in subphase 1.1

Subphase 1.1 created the top-level split only. It did not create the nested directories in the tree above. The Product Owner has since accepted subphase 1.1.

Subphase 1.2 is accepted. It initialized the Vue 3, TypeScript, and Vite application inside the existing `frontend/` directory. It did not create the nested frontend directories in the tree above.

Subphase 1.3 is accepted. It initialized Django and Django REST Framework inside the existing `backend/` directory: the `config` package, `manage.py`, and `apps/health` for `GET /api/v1/health/`. It did not create the domain apps or `services/` in the tree above, and it did not configure PostgreSQL.

Subphase 1.4 is accepted. It added frontend lint, format, and type-check tooling, Ruff, pytest, and `backend/tests/test_health.py`. It did not create the domain apps or `services/` in the tree above.

Subphase 1.5 is accepted. It added `frontend/src/api/`, the `VITE_API_BASE_URL` default `/api/v1`, and a Vite development proxy from `/api` to `http://127.0.0.1:8000`. The frontend calls `GET /api/v1/health/` only. It did not create the nested feature directories in the tree above, and it did not add CORS or bind Django to a public interface. Phase 1 is complete.

Subphase 2.1 is not accepted. Tasks 2.1.1–2.1.4 are in review. The backend uses Django's PostgreSQL backend and the pinned `psycopg` 3.3.9 driver. `apps/health/migrations/0001_initial.py` is an empty migration because the project has no domain models. Task 2.1.5 is blocked: migration apply and rollback were not run. Subphase 2.2 is not started. The nested domain directories in the tree above are still created only when the phase that needs them begins.

`frontend/src/` is the frontend source root. `backend/` is the backend root. `storage/` is local original-document storage outside the frontend tree. `.gitignore` keeps the contents of `storage/` out of Git and keeps `.gitkeep`. Boundary notes in `frontend/README.md` and `backend/README.md` record the same separation: the frontend calls the REST API, and the backend owns business rules, persistence, and file access.

The nested frontend areas and the nested backend domain areas in the logical target above are unchanged as the later target. They are created when the phase that needs them begins. The selected npm versions are recorded in `frontend/package.json` and `frontend/package-lock.json`. The selected Python package versions are recorded in `backend/requirements.txt`. Neither list is part of this architecture contract.

---

## 6. Core domain model

The following entities represent the proposed initial data model.

### 6.1 Customer

Represents a business customer placing orders.

Fields:

- `id`
- `customer_number`
- `name`
- `status`
- `created_at`
- `updated_at`

### 6.2 ShipTo

Represents a delivery location associated with a customer.

Fields:

- `id`
- `customer_id`
- `code`
- `name`
- `address`
- `status`

A customer may have multiple delivery locations.

### 6.3 Product

Represents an internal product catalogue entry.

Fields:

- `id`
- `sku`
- `name`
- `base_unit`
- `status`

### 6.4 CustomerProductMapping

Connects a customer's product identifier to an internal product.

Fields:

- `id`
- `customer_id`
- `customer_product_code`
- `product_id`
- `description`
- `status`

A mapping must not be treated as confirmed if it is ambiguous or unverified.

### 6.5 Order

Represents an incoming customer order.

Fields:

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
- `source` — `seed` or `intake`
- `extracted_customer_number`
- `extracted_customer_name`

Section 6.11 is the authoritative field dictionary. Dates and references may be absent or unresolved. They must not be invented. The review workflow cannot create a customer.

### 6.6 OrderLine

Represents one product line in an order.

Fields:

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

Fields:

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

Document statuses:

| Status | Meaning |
|---|---|
| `uploaded` | The original file has been successfully received and stored. |
| `processing` | A processing attempt is currently running for this document. |
| `processed` | A processing attempt completed successfully and produced extraction results. |
| `processing_failed` | The latest processing attempt failed due to a technical or unexpected processing error. |
| `unsupported` | The file was received, but its content or layout cannot be processed by the currently supported deterministic pipeline. |
| `deleted` | The document has been explicitly deleted according to the applicable deletion rules. |

The permitted document transitions are the table in section 7.2. That table is authoritative.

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

Fields:

- `id`
- `document_id`
- `started_at`
- `completed_at`
- `status`
- `processor_version`
- `error_summary`

Processing-attempt statuses:

- `running`
- `succeeded`
- `failed`
- `unsupported`

Each attempt is an independent historical record. A new attempt must not overwrite or erase previous attempts.

The attempt status describes the outcome of that particular attempt. The associated Document status describes the document's current processing state.

Processing error codes, retry behaviour, and the 30-second limit are defined below and in sections 7 and 9.

### 6.9 ProcessingError

Represents a structured error produced during a document processing attempt.

A ProcessingAttempt may have zero, one, or multiple associated ProcessingError records.

Fields:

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

Unresolved order fields are not ProcessingErrors. They are blocking validation issues in the order review model. The local MVP does not use a separate non-blocking warning category.

The stable processing error codes for the synthetic MVP are:

| Code | Category | Attempt outcome | Retryable | Meaning |
|---|---|---|---|---|
| `unsupported_layout` | `unsupported_document` | `unsupported` | yes | The file is a PDF or XLSX, but it does not match a supported synthetic layout |
| `empty_document` | `document_reading` | `unsupported` | yes | No text or no usable cells were read |
| `document_read_failed` | `document_reading` | `failed` | yes | The parser could not read an otherwise supported file |
| `processing_timeout` | `internal` | `failed` | yes | Processing exceeded 30 seconds |
| `internal_processing_error` | `internal` | `failed` | yes | An unexpected processing fault |

An unresolved customer, product, quantity, unit, date, or price is not a `ProcessingError`. Those outcomes use a succeeded attempt and order validation issues.

### 6.10 Field provenance

The only provenance categories are `extracted`, `suggested`, and `human_confirmed`.

A unique exact match is stored as `suggested`. It is resolved for validation, and it is not `human_confirmed` until an employee selects or edits it. A `suggested` value is never treated as `human_confirmed`.

#### Storage

Django persists three models in PostgreSQL.

`FieldValue` stores the current provenance of one field. One row exists for each combination of `entity_type`, `entity_id`, and `field_name`.

| Column | Type | Rule |
|---|---|---|
| `entity_type` | string | `order` or `order_line` |
| `entity_id` | integer | Primary key of that order or line |
| `field_name` | string | Name from the field dictionary |
| `value_text` | string, nullable | Canonical value. Dates are `YYYY-MM-DD`. Decimals use a dot and no thousands separator. Empty when unresolved and no value is held |
| `unresolved` | boolean | True when the field cannot be used for approval |
| `origin` | string | `extracted`, `suggested`, or `human_confirmed` |
| `document_id` | integer, nullable | Source document, when the value came from processing |
| `processing_attempt_id` | integer, nullable | Attempt that produced the current value |
| `actor_label` | string | `system` for processing, `local_user` for an employee action in the local prototype |
| `updated_at` | timestamp | When this current row last changed |

`Order` and `OrderLine` columns hold the same current business values for querying. The application updates those columns and `FieldValue` in one database transaction. `FieldValue` is authoritative for origin and unresolved state.

`FieldValueHistory` is append-only. Every change inserts one row with the previous value, previous origin, previous unresolved flag, new value, new origin, new unresolved flag, actor, optional document, optional processing attempt, and `created_at`.

`ExtractionCandidate` stores a later extraction that must not replace a current value. Columns are `entity_type`, `entity_id`, `field_name`, `processing_attempt_id`, `value_text`, `origin` (`extracted` or `suggested` only), and `created_at`.

#### Reprocessing

When a new attempt produces a value for a field:

- If the field has no `FieldValue`, save it as `extracted` or `suggested`.
- If the current origin is `extracted` or `suggested`, replace the current value, write history, and do not keep the old value as current.
- If the current origin is `human_confirmed`, leave `FieldValue` and the order column unchanged. Insert an `ExtractionCandidate` when the new text differs from the current value.
- Reprocessing never approves an order and never creates a customer, product, or ship-to.

System-owned fields `order_number` and `line_number` have no provenance rows.

### 6.11 Synthetic MVP field dictionary

This dictionary is the approval and export contract for the local synthetic MVP. It is not a customer-specific commercial requirement.

Dates in the database, API, and CSV are `YYYY-MM-DD`. Synthetic documents write dates as `DD.MM.YYYY`. Any other date text is unresolved. An impossible calendar date is unresolved.

Decimals in the API are strings. The decimal separator is a dot. Thousands separators are not used. Quantity allows at most 4 decimal places, must be greater than 0, and must not exceed `999999.9999`. Unit price, when present, allows at most 2 decimal places and must be greater than or equal to 0.

Supported units are exactly `PCE`, `KG`, `M`, and `L`. The parser accepts only these aliases, case-insensitive: `pce`, `pc`, `pcs`, `piece` to `PCE`; `kg` to `KG`; `m`, `meter` to `M`; `l`, `liter` to `L`. Any other unit is unresolved.

The local prototype has blocking validation issues only. It does not have a separate non-blocking warning category. Origin, unresolved state, and extraction candidates are shown directly.

| Field | Type | Required for approval | Optional when absent | Blocks when present but invalid or ambiguous | Unresolved allowed before approval | Manual correction | API | CSV |
|---|---|---|---|---|---|---|---|---|
| `order_number` | string, `OD-` plus six digits | yes | no | no | no | no | plain string | `order_number` |
| `customer_id` | foreign key | yes | no | yes | yes | yes, existing customer only | `customer` object | `customer_number` and `customer_name` from the customer row |
| `extracted_customer_number` | string, max 64 | no | yes | no | yes | yes, as text only | provenance object | not exported |
| `extracted_customer_name` | string, max 200 | no | yes | no | yes | yes, as text only | provenance object | not exported |
| `customer_reference` | string, max 64 | no | yes | no | no | yes | provenance object | `customer_reference` |
| `order_date` | date | yes | no | yes | yes | yes | provenance object | `order_date` |
| `requested_delivery_date` | date | no | yes | yes | yes | yes | provenance object | `requested_delivery_date` |
| `ship_to_id` | foreign key, scoped to the customer | no | yes | yes | yes | yes, existing ship-to of the resolved customer only | `ship_to` object | `ship_to_code` |
| `line_number` | integer, starting at 1 | yes | no | no | no | no | plain integer | `line_number` |
| `source_product_code` | string, max 64 | no | yes | no | no | yes | provenance object | `source_product_code` |
| `product_id` | foreign key | yes | no | yes | yes | yes, existing product only | `product` object | `sku` |
| `description` | string, max 500 | no | yes | no | no | yes | provenance object | `description` |
| `quantity` | decimal | yes | no | yes | yes | yes | provenance object, string | `quantity` |
| `unit` | string enum | yes | no | yes | yes | yes | provenance object | `unit` |
| `unit_price` | decimal | no | yes | yes | yes | yes | provenance object, string, or null | `unit_price` |

`extracted_customer_number` and `extracted_customer_name` never select a customer. `description` never selects a product.

An order also needs at least one line before approval. The backend assigns `order_number` when the order is created. It assigns `line_number` when a line is created. Employees cannot change either value.

Editable order statuses are `needs_review` and `ready_for_approval`. A successful correction sets the edited field to `human_confirmed`. If blocking issues remain, the order stays or returns to `needs_review`. If none remain, it becomes `ready_for_approval`. That transition does not approve the order.

### 6.12 Matching rules

Customer matching uses `customer_number` only.

- One exact, case-sensitive match resolves `customer_id` with origin `suggested`.
- No match, or more than one match, leaves `customer_id` unresolved.
- Name, address, and fuzzy similarity never resolve a customer.
- The review screen cannot create a customer. Unknown customers stay unresolved.
- Processing never inserts a customer, ship-to, product, or mapping.

Ship-to matching runs only after the customer is resolved.

- It compares the extracted ship-to code with `ShipTo.code` for that customer, case-sensitive.
- One exact match sets `ship_to_id` with origin `suggested`.
- No match or more than one match leaves `ship_to_id` unresolved and blocks approval, because a ship-to value was present.
- If the document has no ship-to value, `ship_to_id` stays empty and does not block approval.
- If the customer is unresolved, ship-to stays unresolved.

Product matching, in order:

1. Exact internal `Product.sku`.
2. Exact `CustomerProductMapping.customer_product_code` for the resolved customer.
3. Otherwise unresolved.

If those two checks identify different products, the line stays unresolved and both candidates are returned. No candidate is selected. Description, fuzzy similarity, and AI are not used.

An employee may select an existing product for a line. If the customer is resolved and `source_product_code` is not empty, that explicit selection also upserts one mapping for that customer and code. The upsert is audited. It does not change another line whose product is already `human_confirmed`.

### 6.13 Synthetic seed data

The Django command `seed_synthetic_data` loads the local catalogue and the orders needed before upload exists. It is idempotent on `customer_number`, `sku`, and `order_number`. It is the only way the local MVP creates customers and products, apart from the explicit mapping upsert above and the catalogue import in section 8.5.

| Record | Values |
|---|---|
| Customer `SYN-1001` | Synthetic Timber GmbH. Ship-to codes `MAIN` and `NORTH` |
| Customer `SYN-1002` | Synthetic Electric GmbH. Ship-to code `MAIN` |
| Product `TIM-PLANK-20` | Spruce plank 20x100, unit `PCE` |
| Product `TIM-BOARD-18` | OSB board 18mm, unit `PCE` |
| Product `ELC-CABLE-3` | Cable 3x1.5, unit `M` |
| Mapping | Customer `SYN-1001`, code `CUST-PLANK`, product `TIM-PLANK-20` |
| Order `OD-000001` | `needs_review`, no document, customer unresolved, one line with quantity `1`, unit `PCE`, product unresolved, source product code `UNKNOWN-1` |
| Order `OD-000002` | `ready_for_approval`, no document, customer `SYN-1001`, ship-to `MAIN`, order date `2026-12-05`, one line product `TIM-PLANK-20`, quantity `10`, unit `PCE`, unit price `12.50` |

Seed orders use `source = seed`. Intake orders use `source = intake`. Seed orders exist so the list and review screens have data before document upload is implemented. They are synthetic development data, not evidence of extraction.

---

## 7. Order, document, and processing lifecycles

The backend is the only component that changes these states. Status names are fixed.

### 7.1 Order

| Status | Meaning |
|---|---|
| `draft` | The intake transaction has created the order and has not finished processing. A successful intake response does not leave the order here |
| `processing` | A processing attempt is running. Field edits are rejected |
| `needs_review` | Processing ended, or an employee reopened the order, and approval is not allowed until blocking issues are gone |
| `ready_for_approval` | No blocking issues remain. The order is not approved |
| `approved` | An employee explicitly approved it. Fields are locked |
| `exported` | The demonstration CSV was generated once and stored. The order is immutable in this MVP |
| `processing_failed` | The latest attempt failed technically. Fields from that failed attempt are not saved. Retry is allowed |

| Current | Trigger | Next | Permitted | Condition |
|---|---|---|---|---|
| `draft` | Intake starts processing in the same request | `processing` | yes | File was stored |
| `processing` | Attempt `succeeded`, blocking issues remain | `needs_review` | yes | Includes an unsupported layout: no approvable extracted order is created |
| `processing` | Attempt `succeeded`, no blocking issues | `ready_for_approval` | yes | Required fields are resolved and valid |
| `processing` | Attempt `failed` | `processing_failed` | yes | Technical failure or timeout. No partial field values are kept |
| `processing` | Attempt `unsupported` | `needs_review` | yes | Blocking issue `unsupported_document` is set and field edits cannot clear it |
| `processing_failed` | `POST /api/v1/documents/{id}/process/` | `processing` | yes | A new `ProcessingAttempt` is created |
| `needs_review` | Correction or validation leaves no blocking issues | `ready_for_approval` | yes | `unsupported_document` must already be gone because a later attempt succeeded |
| `needs_review` | Correction still has blocking issues | `needs_review` | yes | Stay in review |
| `ready_for_approval` | Correction creates a blocking issue | `needs_review` | yes | Approval has not happened |
| `ready_for_approval` | `POST /api/v1/orders/{id}/approve/` | `approved` | yes | Revalidation finds no blocking issues |
| `approved` | `POST /api/v1/orders/{id}/reopen/` | `needs_review` | yes | Audit event `order_reopened`. `approved_at` and `approved_by` are cleared. Approval is required again |
| `approved` | `POST /api/v1/orders/{id}/export/` succeeds | `exported` | yes | Export revalidation passed and one `ExportRecord` was stored |
| `exported` | Any edit, reopen, retry, or second export record | none | no | Download the existing export. Do not create another business file |

Field edits return HTTP 409 in `draft`, `processing`, `processing_failed`, `approved`, and `exported`.

An unsupported document does not create extracted lines and cannot be approved. Recovery is a later successful processing attempt, not manual invention of a complete order from an unreadable file. A failed attempt leaves the order in `processing_failed` and does not change it to approved or exported.

### 7.2 Document

| Current | Trigger | Next | Permitted | Condition |
|---|---|---|---|---|
| `uploaded` | Processing starts | `processing` | yes | Inside intake or a retry |
| `processing` | Attempt `succeeded` | `processed` | yes | A readable supported layout was parsed, even when order fields are unresolved |
| `processing` | Attempt `failed` | `processing_failed` | yes | Technical failure |
| `processing` | Attempt `unsupported` | `unsupported` | yes | Layout or empty content is outside the supported fixtures |
| `processing_failed` | Authorised retry | `processing` | yes | New attempt |
| `processed` | Authorised reprocess | `processing` | yes | Order is not `approved` or `exported` |
| `unsupported` | Authorised retry | `processing` | yes | Order is not `approved` or `exported` |
| Any status except `deleted` | Explicit deletion | `deleted` | yes | Phase 11 deletion rules. Audit history remains |

`processed` does not mean the order is ready for approval.

### 7.3 ProcessingAttempt

Each attempt has one status and never changes after it leaves `running`. A retry inserts a new row.

| Current | Trigger | Next | Permitted | Condition |
|---|---|---|---|---|
| `running` | Parse and match finish for a supported layout | `succeeded` | yes | Errors may be empty while order fields remain unresolved |
| `running` | Technical failure or 30-second timeout | `failed` | yes | One or more `ProcessingError` rows |
| `running` | Layout is not one of the synthetic fixtures, or content is empty | `unsupported` | yes | `ProcessingError` code `unsupported_layout` or `empty_document` |
| `succeeded`, `failed`, `unsupported` | Any later work | none | no | History is immutable |

### 7.4 Human-confirmed values

Reprocessing follows section 6.10. Approval records the employee action. It does not rewrite every field origin to `human_confirmed`.

---

## 8. API contracts

Base path: `/api/v1/`. The local single-user prototype has no login and no authorisation header. Human actions use actor label `local_user`. The development server must listen on localhost only. Shared, hosted, public, or real-customer use needs the separate authentication work in Phase 12 and is not authorised by these contracts.

Decimal values in JSON are strings. Dates are `YYYY-MM-DD`. Provenance fields use:

```json
{"value": "2026-12-05", "origin": "extracted", "unresolved": false, "actor": "system", "updated_at": "2026-12-05T18:00:00Z"}
```

`customer`, `ship_to`, and `product` use the same wrapper. A resolved `value` is an object with `id` and the display fields. An unresolved `value` is null.

Error JSON, for every endpoint:

```json
{"error": {"code": "validation_error", "message": "The request is invalid.", "details": [{"field": "quantity", "code": "required", "message": "Quantity is required.", "blocking": true}]}}
```

`details` is an empty array when there is no field list. Error `code` is `validation_error` for HTTP 400, `not_found` for 404, `conflict` for 409, `unsupported_media_type` for 415, `payload_too_large` for 413, and `internal_error` for 500. The API does not return stack traces.

List responses use 1-based `page` and `page_size`. Default `page_size` is 20. Maximum is 100. The body is `count`, `page`, `page_size`, and `results`.

### 8.1 Health

`GET /api/v1/health/`

No request body. `200` returns `{"status": "ok"}`.

### 8.2 Order intake

`POST /api/v1/orders/intake/`

`multipart/form-data` with one field, `file`. Allowed extensions are `.pdf` and `.xlsx`. Maximum size is 10 MiB. A PDF must start with `%PDF`. An XLSX must be a zip file. This is the only order-creation path for uploaded documents.

Processing is synchronous inside this request, with a 30-second limit.

| Result | HTTP | What was stored |
|---|---|---|
| Type or content check fails | 400 | Nothing |
| File is larger than 10 MiB | 413 | Nothing |
| Media type is not PDF or XLSX | 415 | Nothing |
| File is stored and the attempt finishes as `succeeded`, `failed`, or `unsupported` | 201 | Order, document, attempt, and any valid extracted fields |

`201` body:

```json
{"order": {}, "document": {"id": 1, "status": "processed"}, "processing_attempt": {"id": 1, "status": "succeeded", "errors": []}}
```

`order` is the order-detail representation. Its `status` is `needs_review`, `ready_for_approval`, or `processing_failed`. It is not `draft`. `draft` and `processing` occur only inside the transaction.

A failed attempt keeps the original file and writes no extracted order fields. An unsupported attempt writes no lines and sets the blocking issue `unsupported_document`.

### 8.3 Orders

`GET /api/v1/orders/`

Query parameters: `page`, `page_size`, `status`, and `search`. `search` matches `order_number` and `customer_reference` only. `200` returns the list envelope. Each result contains `id`, `order_number`, `status`, `customer_number`, `customer_name`, `customer_reference`, `order_date`, and `updated_at`.

`GET /api/v1/orders/{id}/`

`200` returns `id`, `order_number`, `status`, `source`, provenance fields, `lines`, `validation_issues`, `document` (`id`, `status`, `original_filename`, or null for a seed order), and `candidates`. `404` when the order does not exist.

`PATCH /api/v1/orders/{id}/`

JSON may include `customer_id`, `customer_reference`, `extracted_customer_number`, `extracted_customer_name`, `order_date`, `requested_delivery_date`, and `ship_to_id`. Omitted fields stay unchanged. `customer_id` must already exist. `ship_to_id` must belong to the resolved customer. `200` returns the order detail. `409` when the status is not editable.

### 8.4 Order lines

`POST /api/v1/orders/{id}/lines/`

JSON requires `product_id`, `quantity`, and `unit`. `description` and `unit_price` are optional. The product must already exist. The new line is `human_confirmed`. `201` returns the line. `409` when the order is not editable.

`PATCH /api/v1/order-lines/{id}/`

JSON may include `product_id`, `source_product_code`, `description`, `quantity`, `unit`, and `unit_price`. `200` returns the line and the parent order status. The mapping upsert from section 6.12 applies when the employee changes `product_id`.

`DELETE /api/v1/order-lines/{id}/`

`204` with no body. The history row remains. Deleting the last line is allowed and then blocks approval.

### 8.5 Catalogue reads and import

`GET /api/v1/customers/` and `GET /api/v1/products/` accept `page`, `page_size`, and `search`. Customer search uses `customer_number` and `name`. Product search uses `sku` and `name`.

`GET /api/v1/customers/{id}/` returns the customer and its ship-to rows. `404` when missing.

`GET /api/v1/customers/{id}/product-mappings/` returns `customer_product_code`, `product_id`, and `sku`.

There is no customer-creation endpoint.

`POST /api/v1/catalogue/import/` accepts `multipart/form-data` field `file`, a UTF-8 comma-separated file with header `record_type,customer_number,customer_name,ship_to_code,ship_to_name,sku,product_name,base_unit,customer_product_code`. `record_type` is `customer`, `ship_to`, `product`, or `mapping`. `201` returns counts of created and updated rows. `400` returns row errors and imports nothing. This endpoint maintains synthetic catalogue data. It is not available from order review and it never reads a customer order document.

### 8.6 Documents

`GET /api/v1/documents/{id}/` returns metadata. `404` when missing.

`GET /api/v1/documents/{id}/content/` returns the original bytes with the stored content type. `404` when missing. The PDF preview uses those bytes in the browser. The XLSX preview is a read-only table of the `Order` sheet cells, parsed by the frontend from the same bytes. It is not a pixel-perfect spreadsheet render.

`POST /api/v1/documents/{id}/process/` has no body. It creates a new attempt and runs it synchronously. `200` uses the same `order`, `document`, and `processing_attempt` object as intake. `409` when the order is `approved`, `exported`, or `processing`.

### 8.7 Validation, approval, reopen, and history

`POST /api/v1/orders/{id}/validate/` has no body. `200` returns `eligible_for_approval` and `issues`. Issues use `field`, `code`, `message`, and `blocking`. On an editable order, this also moves the status between `needs_review` and `ready_for_approval`. It never approves.

`POST /api/v1/orders/{id}/approve/` has no body. `200` returns the order detail with status `approved`. `409` when the status is not `ready_for_approval` or revalidation finds a blocking issue.

`POST /api/v1/orders/{id}/reopen/` has no body. `200` returns status `needs_review`. `409` unless the status is `approved`.

`GET /api/v1/orders/{id}/history/` returns `events` with `id`, `event_type`, `actor`, `created_at`, and `metadata`. Metadata does not contain raw document text.

### 8.8 Export

`POST /api/v1/orders/{id}/export/` has no body. The backend revalidates the order.

| Order state | Result |
|---|---|
| `approved`, validation passes | `201` and the new export record. Status becomes `exported`. One CSV file is stored |
| `exported`, validation still passes | `200` and the existing export record. A second record is not created |
| Any other status, or validation fails | `409`. No file is created |

`GET /api/v1/orders/{id}/exports/` returns the export records for that order.

`GET /api/v1/exports/{id}/download/` returns the CSV as `text/csv` with the stored file name. `404` when missing.

The CSV contract is section 11.

---

## 9. Document processing

### 9.1 Supported files

The local MVP parses two layouts, specified in section 10. Use `pypdf` for PDF text and `openpyxl` for XLSX. Text-based PDF and XLSX only. Scanned PDFs, images, email bodies, OCR, and external document services are unsupported. An unsupported file is stored and reported. Its text is not invented.

### 9.2 Synchronous pipeline

1. Validate type and size.
2. Store the original file outside the frontend directory.
3. Create the order, document, and `running` attempt.
4. Read the supported layout.
5. Normalise dates, decimals, and units.
6. Match customer, ship-to, and products.
7. Write provenance and candidates.
8. Validate.
9. Set the final order, document, and attempt statuses.

Step 3 through step 9 commit field values only after a succeeded attempt. A failure rolls field writes back and keeps the stored file and the failed attempt. The whole pipeline runs in the intake request. No queue is used.

### 9.3 Limits

Maximum upload size is 10 MiB. Processing limit is 30 seconds. A timeout marks the attempt `failed` with `processing_timeout` and the order `processing_failed`.

---

## 10. Synthetic document fixtures

These layouts are the only supported extraction inputs. Implementation creates the files from this section. This pass does not add binary fixtures to the repository.

Shared catalogue values are the seed records in section 6.13. Document dates use `DD.MM.YYYY`. Decimal points are dots.

### 10.1 PDF `synthetic-order-valid.pdf`

The file is a one-page text PDF. The extractable text, in order, is:

```text
ORDER DESK SYNTHETIC PDF
CUSTOMER NUMBER: SYN-1001
CUSTOMER NAME: Synthetic Timber GmbH
ORDER REFERENCE: PO-2026-001
ORDER DATE: 05.12.2026
DELIVERY DATE: 12.12.2026
SHIP TO: MAIN
SKU | DESCRIPTION | QTY | UNIT | PRICE
TIM-PLANK-20 | Spruce plank 20x100 | 10 | PCE | 12.50
CUST-PLANK | Spruce plank | 4 | PCE | 12.50
```

Labels and the pipe-separated header row identify the layout. Expected result: attempt `succeeded`, document `processed`, order `ready_for_approval`.

| Target | Value | Origin |
|---|---|---|
| Customer | `SYN-1001` | `suggested` |
| Extracted customer name | Synthetic Timber GmbH | `extracted` |
| Customer reference | `PO-2026-001` | `extracted` |
| Order date | `2026-12-05` | `extracted` |
| Requested delivery date | `2026-12-12` | `extracted` |
| Ship-to | `MAIN` | `suggested` |
| Line 1 | SKU `TIM-PLANK-20`, quantity `10`, unit `PCE`, price `12.50` | product `suggested`, other fields `extracted` |
| Line 2 | source code `CUST-PLANK` mapped to `TIM-PLANK-20`, quantity `4`, unit `PCE`, price `12.50` | product `suggested`, other fields `extracted` |

### 10.2 PDF cases that stay unapproved

Use the same layout and change one part.

| Fixture | Change | Expected |
|---|---|---|
| Unknown customer | `CUSTOMER NUMBER: SYN-9999` | Attempt `succeeded`, customer unresolved, order `needs_review` |
| Missing quantity | First data row quantity empty | Attempt `succeeded`, that quantity unresolved and blocking |
| Unsupported unit | Unit `BOX` | Attempt `succeeded`, unit unresolved and blocking |
| Invalid date | `ORDER DATE: 32.13.2026` | Attempt `succeeded`, order date unresolved and blocking |
| Empty text | No extractable text | Attempt `unsupported`, code `empty_document`, order `needs_review`, issue `unsupported_document`, no lines |
| Conflicting identifiers | A test mapping sends `TIM-PLANK-20` to a different product from the SKU | Attempt `succeeded`, line product unresolved, both candidates returned, neither selected |

A PDF that does not contain the label `CUSTOMER NUMBER:` and the header `SKU | DESCRIPTION | QTY | UNIT | PRICE` is `unsupported_layout`.

### 10.3 XLSX `synthetic-order-valid.xlsx`

Workbook sheet name `Order`.

| Cell | Value |
|---|---|
| A1 | `Customer Number` |
| B1 | `SYN-1001` |
| A2 | `Order Reference` |
| B2 | `PO-2026-002` |
| A3 | `Order Date` |
| B3 | `05.12.2026` |
| A4 | `Delivery Date` |
| B4 | `20.12.2026` |
| A5 | `Ship To` |
| B5 | `NORTH` |
| A7:E7 | `SKU`, `Description`, `Quantity`, `Unit`, `Price` |
| A8:E8 | `TIM-BOARD-18`, `OSB board 18mm`, `2.5`, `PCE`, `30.00` |

Row 6 is blank. Header names match exactly. Expected result: attempt `succeeded`, customer `SYN-1001`, ship-to `NORTH`, order date `2026-12-05`, delivery date `2026-12-20`, reference `PO-2026-002`, one line for `TIM-BOARD-18`, quantity `2.5`, unit `PCE`, price `30.00`, order `ready_for_approval`.

### 10.4 XLSX failure cases

| Fixture | Change | Expected |
|---|---|---|
| Missing sheet | No sheet named `Order` | Attempt `unsupported`, code `unsupported_layout`, no lines |
| Missing header | Row 7 labels differ | Attempt `unsupported`, code `unsupported_layout` |
| Bad quantity | Quantity `abc` | Attempt `succeeded`, quantity unresolved and blocking, order `needs_review` |

---

## 11. Demonstration CSV

This file checks the review and export workflow. It is not an ERP import format.

| Rule | Value |
|---|---|
| Encoding | UTF-8, no byte-order mark |
| Delimiter | Comma |
| Quoting | RFC 4180. Quote a field that contains a comma, quote, or line break. Double an internal quote |
| Newline | CRLF |
| Header row | Required |
| Rows | One data row per order line. Header fields repeat on each line |
| Decimals | Dot, no thousands separator. Quantity keeps significant digits up to 4 decimal places. Unit price has 2 decimal places when present |
| Dates | `YYYY-MM-DD` |
| Empty optional value | Empty field, not the text `null` |
| File name | `{order_number}.csv` |

Column order:

1. `order_number`
2. `customer_number`
3. `customer_name`
4. `customer_reference`
5. `order_date`
6. `requested_delivery_date`
7. `ship_to_code`
8. `line_number`
9. `sku`
10. `source_product_code`
11. `description`
12. `quantity`
13. `unit`
14. `unit_price`

Export is allowed only after the order is `approved` and a fresh validation pass finds no blocking issues. The first success stores one `ExportRecord` with `export_format = demonstration_csv`, `status = succeeded`, the file reference, actor `local_user`, and the timestamp. The order becomes `exported`.

A second export request for that order returns the same record and the same file. It does not write another export row. Exported orders cannot be edited. A correction after export is outside this MVP.

---

## 12. Authentication and local access

The local synthetic MVP does not ask for a login. That choice is limited to one operator on localhost.

The application must not be exposed on a shared network or the public internet under this choice. Hosted use, pilot use, and real customer data require Phase 12 authentication and the relevant gate in `docs/10_DEVELOPMENT_PLAN.md`. Production hosting is not selected.

---

## 13. Security for the local MVP

- Synthetic data only.
- No secrets in Git.
- Settings come from the environment.
- Uploaded files stay outside the public frontend directory.
- The backend serves file bytes.
- Upload type and size are checked.
- Logs omit raw document contents and secrets.
- No external AI, OCR, or document-processing service.
- Deletion in Phase 11 must not remove audit history that the deletion contract says to keep.

A separate security review is required before real customer documents are processed.

---

## 14. Error handling

Upload rejection, unsupported layout, technical processing failure, unresolved business fields, approval conflict, and export conflict stay distinct. Processing failures use `ProcessingError`. Business problems use validation issues. The codes in sections 6.9 and 8 are the local set.

---

## 15. Testing

Backend tests cover field constraints, every permitted and rejected transition, provenance, reprocessing of `human_confirmed` values, exact matching, validation, approval, reopen, idempotent export, upload limits, and the error JSON.

Frontend tests cover the order list, order detail, editing, blocking issues, approval and export availability, and API errors.

One integration path runs the valid PDF and the valid XLSX from upload through correction, approval, and CSV download. Other cases cover unknown customer, ambiguous product, missing quantity, unsupported file, failed processing, rejected approval, rejected export, and reprocessing after a human correction.

---

## 16. Excluded from this architecture

Microservices, Kubernetes, message brokers, background workers, direct ERP integration, inbox monitoring, customer portals, multi-tenant SaaS, mobile applications, autonomous approval, OCR, external AI, and arbitrary layout recognition are outside the local MVP.

---

## 17. Decision status

| Decision | Choice for the local synthetic MVP | Status |
|---|---|---|
| Frontend | Vue 3, TypeScript, Vite | Approved for the local MVP |
| Backend | Python, Django, Django REST Framework | Approved for the local MVP |
| Database | PostgreSQL | Approved for the local MVP |
| Architecture | Modular monolith | Approved for the local MVP |
| API | Versioned REST, contracts in section 8 | Approved for the local MVP |
| File storage | Local filesystem behind a storage abstraction | Approved for the local MVP |
| Extraction | Deterministic PDF and XLSX layouts in section 10 | Approved for the local MVP |
| Processing | Synchronous, 30-second limit | Approved for the local MVP |
| Provenance | Section 6.10 | Approved for the local MVP |
| Authentication | No login on localhost. Required before shared or hosted use | Approved for the local MVP |
| Export | Section 11 | Approved for the local MVP |
| AI and OCR | Not in the local MVP | Approved exclusion |

Production infrastructure, a customer-specific ERP file, real document layouts, and pilot hosting remain open. They do not change this local baseline.

Django is the backend. FastAPI is not an open comparison.

---

## 18. What remains outside this baseline

The following items stay open because they need a real customer. They do not block local implementation:

- Beachhead vertical and buyer.
- Real mandatory fields and real document layouts.
- Customer-specific ERP import format.
- Hosting region, retention period, and production deployment.
- Whether operator and approver are different people in a shared deployment.

Phase 12 and the pilot sections of the application plan cover those decisions when that work starts.

---

## 19. Readiness

**Product Owner approval, local synthetic MVP only.** The Product Owner has approved this document as the architecture and contract baseline for local development with synthetic data.

This approval means:

- The architecture and the contracts in this document are approved.
- Application code has not been written, and this approval does not accept any application code.
- Phase 1 in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` is authorised to begin and has not started. The next implementation task is 1.1.1. It starts when the Product Owner assigns that implementation task.

The three bullets above record what the approval meant when it was given. They are not the live progress tracker. Live progress is section 8 of `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`. Phase 1 is complete. The Product Owner has accepted subphases 1.1, 1.2, 1.3, 1.4, and 1.5. Phase 2 has started at subphase 2.1 only. That subphase is not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked because local PostgreSQL credentials were not available and migration apply and rollback were not verified. Subphase 2.2 is not started.

This approval does not mean:

- permission to use real or anonymised customer data (Gate B);
- permission to use external AI or OCR (Gate C);
- acceptance of a functional MVP (Gate D);
- permission to run a customer pilot (Gate E);
- approval of shared deployment, production architecture, or production use (Gate F).

Deletion and retention, formerly application-plan task 0.7.6, are Phase 11 work. They are not part of this baseline. The customer retention period remains open.

If a later product requirement conflicts with this document, stop and correct the documents before coding around the conflict.
