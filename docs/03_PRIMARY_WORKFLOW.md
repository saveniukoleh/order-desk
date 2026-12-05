# 3. Primary User Workflow

## 3.1 Happy path

1. An employee opens Order Desk.
2. The employee uploads an order document in PDF or XLSX format.
3. The backend accepts the upload through a single order-intake operation.
4. The operation creates a new `Order` with status `draft` and a linked `Document` record containing the original file metadata and storage reference.
5. The original file is stored in the configured file storage.
6. The backend starts document processing and creates a new `ProcessingAttempt` with status `running`.
7. The `Document` status changes to `processing`, and the processing attempt is associated with that document.
8. The system extracts order header fields and line items from the document.
9. The system identifies or suggests the customer and matches order lines against the distributor's product catalogue where possible.
10. The processing attempt is completed with an outcome of `succeeded`, `failed`, or `unsupported`.
11. The `Document` status is updated to reflect the processing outcome.
12. If processing succeeds, the `Order` moves to `needs_review` or `ready_for_approval`, depending on extraction completeness and validation results.
13. The system validates extracted and matched data, identifying missing, ambiguous, or invalid values.
14. The employee reviews the extracted order and its line items.
15. The employee corrects values, confirms or changes product matches, and resolves outstanding issues.
16. Extracted values, system suggestions, and human-confirmed values remain distinguishable.
17. When all blocking issues are resolved, the `Order` can move to `ready_for_approval`.
18. The employee explicitly approves the order.
19. The `Order` moves to `approved`.
20. The backend verifies that the order is in `approved` status and passes all export eligibility checks.
21. The system generates a deterministic demonstration CSV using the documented, fixed export schema.
22. The system records the successful export event and moves the `Order` to `exported`.
23. The employee downloads the demonstration CSV and continues the existing ERP import process outside Order Desk. Order Desk does not submit or post the order directly to the ERP.

**Order intake and record creation rules:**

**Demonstration export rules:**

- The initial MVP uses one deterministic demonstration CSV schema documented in the technical contracts.
- The demonstration CSV is generated only for explicitly approved orders that pass backend export eligibility checks.
- The demonstration export uses synthetic data during the initial prototype stage.
- The demonstration CSV is not a customer-specific ERP import format.
- No direct ERP integration, automatic ERP submission, or posting is included in the MVP.
- A customer-specific ERP import format must be defined and validated separately for each pilot, based on the customer's ERP requirements, field mapping, encoding, delimiter, and import procedure.
- The ERP remains the system of record. Order Desk only generates the export file; the customer continues the existing ERP import process outside Order Desk.
- The backend records each successful export event and prevents unapproved or invalid orders from being exported.

## 3.2 Exception paths

### Unknown customer
- Do not assign a guessed customer.
- Mark the order as `needs_review`.
- Ask the operator to select or create a mapping, subject to pilot rules.

### Ambiguous product
- Show candidate catalogue matches, if available.
- Explain the matching evidence where practical.
- Require the operator to choose the correct item.

### Missing or unclear quantity / unit
- Mark the line item as incomplete.
- Do not export an invalid order as approved.

### Conflicting values
- Preserve the source document.
- Show the extracted value and allow a correction.
- Record the final corrected value and, where feasible, the original extraction.

### Unsupported or unreadable document

- Preserve the original file and Document record.
- If the file format, content, or document layout is outside the supported processing scope, mark the `ProcessingAttempt` as `unsupported` and the `Document` as `unsupported`.
- If the file should be supported but cannot be read because of corruption, an unexpected processing error, or another technical failure, mark the `ProcessingAttempt` as `failed` and the `Document` as `processing_failed`.
- Keep the associated `Order` recoverable and do not allow approval or export while required order data remains unavailable or unresolved.
- Explain the reason to the operator in plain language.
- Do not fabricate extracted values or silently treat an unsupported document as successfully processed.
- Allow manual handling or a later processing attempt when appropriate.

### Processing failure

- Keep the original Document record and file.
- Mark the latest ProcessingAttempt as `failed`.
- Set the Document status to `processing_failed`.
- Keep the associated Order in a state that allows recovery; do not mark it as approved or exported.
- Show an actionable error to the operator.
- Allow an authorised retry, creating a new ProcessingAttempt.

### Unsupported document

- Preserve the original file.
- Mark the ProcessingAttempt as `unsupported`.
- Set the Document status to `unsupported`.
- Explain which format, content, or layout limitation prevented processing.
- Do not fabricate extracted values.
- Allow manual handling or a later processing attempt when support becomes available.

## 3.3 Proposed order lifecycle

The following order lifecycle is the canonical proposed model for the application. It must remain consistent across the product scope, architecture, API, and implementation documentation.

### Order statuses

| Status | Meaning |
|---|---|
| `draft` | An order record exists but document processing has not started. |
| `processing` | The system is processing the associated document and extracting order data. |
| `needs_review` | Processing has completed, but the order contains missing, ambiguous, or unconfirmed information requiring operator attention. |
| `ready_for_approval` | Required fields and validation checks are satisfied. The order is ready for explicit human approval. |
| `approved` | An authorised operator has explicitly approved the order. |
| `exported` | A CSV export has been successfully generated and recorded for the approved order. |
| `processing_failed` | Document processing failed and the order requires a retry or other recovery action. |

### Proposed transitions

| Current status | Allowed next status | Condition |
|---|---|---|
| `draft` | `processing` | Processing is explicitly started. |
| `processing` | `needs_review` | Processing completes and operator review is required. |
| `processing` | `ready_for_approval` | Processing completes and all required fields pass validation. |
| `processing` | `processing_failed` | Processing fails. |
| `processing_failed` | `processing` | An authorised retry is started. |
| `needs_review` | `needs_review` | The order remains under review while corrections are made. |
| `needs_review` | `ready_for_approval` | All required issues are resolved and validation passes. |
| `ready_for_approval` | `needs_review` | A new validation or review issue is identified before approval. |
| `ready_for_approval` | `approved` | An authorised operator explicitly approves the order. |
| `approved` | `exported` | A valid export is successfully generated and recorded. |

### Lifecycle invariants

- `uploaded` is not an order status. Upload and document-intake state must be modelled separately from the order lifecycle.
- `failed` is not an order status. Processing failures use `processing_failed`.
- An order cannot be approved while required fields are missing, ambiguous, or invalid.
- An order cannot be exported unless it is in `approved` status.
- Generating or downloading a CSV must not silently approve an order.
- Reprocessing must not overwrite human-confirmed values.
- Every status transition must be validated by the backend and recorded in the order history or audit trail.
- The backend is the authoritative owner of lifecycle transitions.

### Approval status

Approval is an explicit human action, not an automatic consequence of successful extraction or validation.

Only users with the required permission may approve an order. Detailed roles and permissions remain subject to the relevant implementation and pilot decisions.

### Implementation status

This lifecycle is proposed and must be reconciled with `docs/13_ARCHITECTURE_DECISIONS.md` and the Phase 0 contracts in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` before implementation.

## 3.4 Human control requirements

- No order may be exported before explicit approval.
- The UI must make unresolved fields visible.
- The operator must be able to inspect the original source.
- Corrections must not be silently overwritten by later extraction runs.
- The system must distinguish extracted, suggested, and human-confirmed values.
