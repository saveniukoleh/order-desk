# 3. Primary User Workflow

## 3.1 Happy path

1. An employee opens Order Desk.
2. The employee uploads an incoming customer order document (PDF or XLSX).
3. Order Desk creates an intake record and preserves the original file.
4. The system extracts order header fields and line items.
5. The system attempts to identify the customer and match line items to the imported catalogue.
6. Order Desk validates required fields and flags missing or ambiguous information.
7. The employee opens the review screen.
8. The employee checks the source document against extracted values, corrects fields, and resolves product matches.
9. The employee approves the order.
10. Order Desk generates a CSV in the pilot customer's agreed format.
11. The employee downloads the CSV and continues the existing ERP process.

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
- Mark processing as failed or manual review required.
- Explain the reason in plain language.
- Never fabricate order data.

## 3.3 Initial state model

- `uploaded`
- `processing`
- `needs_review`
- `approved`
- `exported`
- `failed`

State transitions and permissions must be refined during technical design.

## 3.4 Human control requirements

- No order may be exported before explicit approval.
- The UI must make unresolved fields visible.
- The operator must be able to inspect the original source.
- Corrections must not be silently overwritten by later extraction runs.
- The system must distinguish extracted, suggested, and human-confirmed values.
