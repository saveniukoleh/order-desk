# 2. Proposed MVP Scope

**Status:** Proposed scope for validation; not yet approved for implementation.

## 2.1 MVP objective

Demonstrate that a distributor can turn real incoming email/PDF/Excel orders into accurate, reviewable structured order drafts faster than its current manual process.

## 2.2 Included in the first demonstrator

### A. Document intake
- Upload a PDF or XLSX file through a simple web interface.
- Support a small set of representative document layouts selected from pilot samples.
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
- Export approved orders to a documented CSV format.
- Include validation errors and a clear export status.
- The CSV schema must be agreed with the first pilot customer.

### F. Basic operational controls
- Basic authentication for pilot users.
- Clear processing states: uploaded, processing, needs review, approved, exported, failed.
- Error logging sufficient to diagnose failed documents.
- Basic audit trail for corrections and approval.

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

## 2.5 Release gates

- **Gate 0 — Discovery:** confirm repeated pain and access to representative documents.
- **Gate 1 — Feasibility:** test extraction and catalogue matching on anonymised samples.
- **Gate 2 — Pilot readiness:** agree workflow, CSV schema, data handling, and success metrics.
- **Gate 3 — MVP build:** implement only the approved pilot scope.
- **Gate 4 — Pilot evaluation:** compare measured outcomes with the customer's current process.
