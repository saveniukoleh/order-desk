# 3. Primary User Workflow

## 3.1 Happy path

1. An employee opens Order Desk.
2. The employee uploads an order document in PDF or XLSX format.
3. The backend accepts the upload through a single order-intake operation.
4. The operation creates a new `Order` with status `draft` and a linked `Document` record containing the original file metadata and storage reference.
5. The original file is stored in the configured file storage.
6. In the same request the backend starts synchronous document processing and creates a `ProcessingAttempt` with status `running`. The order moves from `draft` to `processing` inside that request.
7. The `Document` status changes to `processing`.
8. The system extracts order header fields and line items when the file matches a supported synthetic layout.
9. The system resolves the customer only by an exact `customer_number`, and matches lines by exact SKU or exact customer-specific mapping.
10. The processing attempt finishes as `succeeded`, `failed`, or `unsupported`.
11. The `Document` status is updated to the matching outcome.
12. The intake response returns the finished order status: `needs_review`, `ready_for_approval`, or `processing_failed`. It does not return `draft`. The backend assigns `order_number`. The customer's own reference stays in `customer_reference`.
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
- Resolve a customer only by an exact `customer_number` match against synthetic catalogue data.
- Do not infer a customer from a name, address, or fuzzy similarity.
- If there is no unique match, leave the customer unresolved and keep the order in `needs_review`.
- The employee may select an existing customer. The employee cannot create a customer from review.
- Do not create a customer, product, or ship-to while processing a document.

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
- Recovery is a later processing attempt after the layout is supported. Field edits cannot turn an unsupported document into an approvable order.

## 3.3 Order lifecycle

The authoritative state tables for orders, documents, and processing attempts are in `docs/13_ARCHITECTURE_DECISIONS.md`, section 7. The rules below are the business summary. Field names, validation, API responses, fixtures, and the demonstration CSV are also defined there.

### Order statuses

| Status | Meaning |
|---|---|
| `draft` | The intake transaction has created the order and has not yet finished processing. A completed intake response does not leave the order in this status. |
| `processing` | The system is processing the associated document and extracting order data. |
| `needs_review` | Processing has completed, but the order contains missing, ambiguous, or unconfirmed information requiring operator attention. |
| `ready_for_approval` | Required fields and validation checks are satisfied. The order is ready for explicit human approval. |
| `approved` | An authorised operator has explicitly approved the order. |
| `exported` | A CSV export has been successfully generated and recorded for the approved order. |
| `processing_failed` | Document processing failed and the order requires a retry or other recovery action. |

Permitted transitions, including reopen, unsupported documents, and idempotent export, are specified only in `docs/13_ARCHITECTURE_DECISIONS.md`, section 7. Do not infer a transition that is absent from that table.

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

In the local single-user prototype the employee can approve without a login. Shared or hosted use requires a separate authentication decision. Approval is still an explicit action.

### Resolved lifecycle rules

- An unsupported document stores the file, creates no extracted lines, sets order status `needs_review`, and sets a blocking issue that field edits cannot clear. The order cannot be approved until a later attempt actually parses a supported layout.
- A technical failure sets the order to `processing_failed`, keeps the file, saves no partial extracted fields, and stays visible. Retry creates a new `ProcessingAttempt`.
- Field edits are rejected while the order is `processing`, `processing_failed`, `approved`, or `exported`.
- An approved order is locked. `POST /api/v1/orders/{id}/reopen/` moves it to `needs_review`, clears the approval record, and requires approval again.
- The first successful export moves `approved` to `exported` and stores one CSV. A repeat request returns that same export and does not create a second file.
- An exported order cannot be edited or reopened in the local MVP.
- Reprocessing never overwrites a `human_confirmed` value.

These rules are approved for the local synthetic MVP. Section 7 of the architecture document is the only transition table.

## 3.4 Human control requirements

- No order may be exported before explicit approval.
- The UI must make unresolved fields visible.
- The operator must be able to inspect the original source.
- Corrections must not be silently overwritten by later extraction runs.
- The system must distinguish extracted, suggested, and human-confirmed values.
