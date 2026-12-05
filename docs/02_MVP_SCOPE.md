# 2. Proposed MVP Scope

**Status:** Proposed scope for validation; not yet approved for implementation.

## 2.1 MVP objective

Demonstrate that a distributor can turn real incoming email/PDF/Excel orders into accurate, reviewable structured order drafts faster than its current manual process.

## 2.2 Included in the first demonstrator

### A. Document intake
- Upload a PDF or XLSX file through a simple web interface.
- The initial prototype must use a small set of explicitly defined synthetic document layouts. Real or anonymised customer/pilot layouts must wait until Gate B authorises the use of customer-provided data.
- Store the original file and associate it with an intake record.

### B. Data extraction
Extract, where present:
- customer identity;
- customer order/reference number;
- order date;
- requested delivery date;
- delivery address / ship-to reference;
- line-item description;
- customer SKU and/or supplier SKU;
- quantity;
- unit of measure;
- unit price only if the pilot workflow requires it.

### C. Catalogue matching
- Match extracted line items against a small imported product catalogue.
- Use deterministic identifiers and rules first.
- Present uncertain or ambiguous matches for human resolution.
- Do not invent a match when confidence is insufficient.

### D. Review and correction
- Show extracted order fields and line items.
- Show warnings and unresolved fields.
- Allow the operator to edit values and select the correct catalogue item.
- Require explicit approval before export.

### E. Export

- Export approved orders to a deterministic demonstration CSV format with one documented, fixed schema.
- Generate the CSV only after backend validation confirms that the order is explicitly approved and eligible for export.
- Record the export event and expose a clear export status.
- Make validation errors visible before approval and export.
- Use synthetic data for the initial demonstration export.

The demonstration CSV is intended to validate the order review, approval, and export workflow. It is not a customer-specific ERP import format and does not represent a direct ERP integration.

A customer-specific ERP import format must be defined and validated separately for each pilot, based on the customer's ERP requirements, field mapping, encoding, delimiter, and import procedure.

The ERP remains the system of record. The customer continues the existing ERP import process outside Order Desk.

### F. Basic operational controls

- Basic authentication for pilot users, subject to the applicable pilot authorisation and security requirements.
- Use the proposed order lifecycle defined in `docs/03_PRIMARY_WORKFLOW.md`:
  - `draft`
  - `processing`
  - `needs_review`
  - `ready_for_approval`
  - `approved`
  - `exported`
  - `processing_failed`
- Keep document-intake and document-processing states separate from the order lifecycle.
- Provide clear processing errors and recovery information for failed documents.
- Maintain an audit trail for order status transitions, human corrections, approval, and export events.
- Enforce lifecycle transitions and export eligibility on the backend.
- Do not allow export unless the order has been explicitly approved and passes the required validation checks.

## 2.3 Explicitly excluded from MVP

- Direct SAP, Microsoft Dynamics, Sage, DATEV, or other ERP integration.
- Autonomous submission or posting of orders into an ERP.
- Automatic email inbox connection and background email monitoring.
- Multiple tenants / self-service SaaS onboarding.
- Complex role and permission management.
- Supplier-side procurement automation.
- CRM, WMS, inventory management, analytics dashboards.
- Autonomous price negotiation or price changes.
- Automatic customer communication.
- Mobile application.
- Broad support for every document format and every customer template.

These exclusions can be reconsidered only when customer evidence justifies them.

## 2.4 MVP success criteria

The first pilot should measure:
1. **Extraction accuracy:** correctness of key header fields and line items against manually verified ground truth.
2. **Matching accuracy:** percentage of line items matched to the correct catalogue item.
3. **Review effort:** operator time required to correct and approve an order.
4. **End-to-end time:** current manual processing time versus Order Desk-assisted time.
5. **Operational reliability:** percentage of pilot documents processed without a blocking failure.
6. **Commercial signal:** willingness to run a paid pilot or commit budget for continued use.

Thresholds must be agreed with the pilot customer before the pilot begins. Do not invent universal accuracy targets before inspecting the documents.


## 2.5 Approval gates and project stages

Order Desk uses the canonical approval and authorisation model defined in:

`docs/10_DEVELOPMENT_PLAN.md` — Section 7: Approval gates.

This document does not define a separate Gate 0–4 system.

### Canonical approval gates

The project uses the following gates:

- **Gate A — Synthetic prototype development authorisation:** permits local development and testing with synthetic data. It does not constitute architecture approval or authorise implementation before Phase 0 approval.
- **Gate B — Real customer data authorisation:** required before using real or anonymised customer documents, catalogues, or other customer-provided operational data.
- **Gate C — External AI/OCR processing authorisation:** required before sending customer document content to external AI, OCR, or document-processing providers.
- **Gate D — Functional MVP acceptance:** explicit Product Owner acceptance of the implemented functional MVP.
- **Gate E — Customer pilot authorisation:** required before starting a controlled pilot with a specific customer.
- **Gate F — Production deployment authorisation:** required before production deployment or routine operational use.

Passing one gate does not automatically pass another. Refer to `docs/10_DEVELOPMENT_PLAN.md` for the complete definitions and prerequisites.

### Project validation and delivery stages

The following activities describe the work sequence. They are not approval gates:

1. **Customer discovery:** investigate the problem, target segment, current workflow, and willingness to engage.
2. **Workflow and data validation:** obtain appropriately authorised representative samples and document real operational requirements.
3. **Technical feasibility:** evaluate extraction, matching, and review effort against manually verified examples.
4. **Product and pilot definition:** define a narrow customer-specific workflow, requirements, export expectations, and success metrics.
5. **Commercial validation:** evaluate buyer interest, willingness to pay, and the commercial case.

These activities are tracked in `docs/11_CURSOR_TASK_PLAN.md`.

Application implementation is tracked separately in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.

### Important separation

- Gate A authorises synthetic-data prototype development, but Phase 1 implementation remains blocked until the Product Owner explicitly approves the Phase 0 architecture and implementation baseline.
- Technical prototype progress does not prove customer demand, extraction accuracy on real customer documents, commercial viability, or pilot readiness.
- Customer-data use, external AI/OCR processing, customer pilots, and production deployment each require their applicable explicit authorisations.
- No customer-specific export schema or pilot requirement should be treated as agreed until validated with the relevant customer.
