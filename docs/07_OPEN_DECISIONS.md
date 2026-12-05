# Order Desk — Open Decisions and Risks

**Version:** 2.0  
**Date:** 5 December 2026  
**Status:** Active decision register

---

## 1. Purpose

This document records unresolved product, technical, commercial, and customer-pilot decisions.

Its purpose is to prevent assumptions from silently becoming product requirements or implementation constraints.

Every open decision must have:

- A clear description.
- Its impact on the product or implementation.
- The evidence required to resolve it.
- An owner or decision authority.
- A status.

Not every open decision blocks development.

Decisions are classified according to when they must be resolved.

---

## 2. Decision categories

### Category A — Required before implementation

These decisions affect the application foundation, data model, or core business rules.

They must be resolved during Phase 0 of `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.

Examples:

- Frontend and backend stack.
- Database.
- Initial domain model.
- Order lifecycle.
- Field provenance.
- API contracts.
- Synthetic document layouts.
- Demonstration CSV format.

### Category B — Required before functional MVP completion

These decisions affect the reliability and completeness of the initial application.

They may be resolved during implementation, but must be settled before the corresponding functionality is accepted.

Examples:

- Exact validation rules.
- File-size and processing-time limits.
- Retry behavior.
- Authentication and minimum permissions.
- Error handling.
- Data deletion behavior.

### Category C — Requires customer discovery or pilot evidence

These decisions must not be guessed during prototype development.

Examples:

- Initial target vertical.
- Actual mandatory customer fields.
- Real customer document layouts.
- Customer-specific SKU mapping.
- ERP import format.
- Hosting and retention requirements.
- Measurable customer ROI.
- Willingness to pay.

---

## 3. Product and market decisions

| ID | Decision / unknown | Impact | Resolution method | Priority |
|---|---|---|---|---|
| P-01 | Which industry is the first beachhead? | Determines document patterns and sales positioning. | Compare interviews and sample orders across 2–3 verticals. | Category C |
| P-02 | Who is the economic buyer? | Determines sales process and pricing. | Interview operations managers and business owners. | Category C |
| P-03 | What is the actual order-entry workflow? | Determines where Order Desk creates value. | Map the process with prospective customers. | Category C |
| P-04 | What is the baseline order-processing time? | Needed to calculate ROI. | Measure current manual processing. | Category C |
| P-05 | What measurable improvement justifies payment? | Determines product viability and pricing. | Define pilot metrics with a buyer. | Category C |
| P-06 | Is document upload acceptable, or is inbox integration essential? | Changes scope and security requirements. | Test upload workflow during discovery. | Category C |
| P-07 | How many orders and documents are processed daily? | Influences performance and operational design. | Obtain real operating-volume estimates. | Category C |
| P-08 | Is the working name Order Desk usable? | Branding and domain may conflict with existing products. | Perform name, domain, and trademark checks before public launch. | Category C |

No market assumption should be presented as a validated customer fact until supported by evidence.

---

## 4. Customer workflow and data decisions

| ID | Decision / unknown | Impact | Resolution method | Priority |
|---|---|---|---|---|
| C-01 | Which order fields are mandatory for the first customer? | Determines validation and approval rules. | Inspect real order-entry requirements. | Category C |
| C-02 | Which delivery-location identifiers are available? | Determines ShipTo matching. | Inspect anonymised customer examples. | Category C |
| C-03 | How are customer-specific product codes maintained? | Determines catalogue mapping requirements. | Obtain customer catalogue and sample orders. | Category C |
| C-04 | Are substitutions or alternative products allowed? | Affects matching and review rules. | Discuss with operational users. | Category C |
| C-05 | How are quantities and units represented? | Affects parsing and validation. | Inspect representative documents. | Category C |
| C-06 | Which dates and references are operationally required? | Affects mandatory fields. | Map the customer's order-entry process. | Category C |
| C-07 | What happens when an order contains conflicting information? | Determines review and exception handling. | Observe real workflows and agree resolution rules. | Category C |

Synthetic prototype rules may be defined for demonstration purposes, but must not be treated as universal customer requirements.

---

## 5. Technical decisions

These decisions are intended to be resolved before or during Phase 0.

| ID | Decision | Proposed direction | Status |
|---|---|---|---|
| T-01 | Frontend framework | Vue 3 + TypeScript + Vite | Proposed |
| T-02 | Backend framework | Python + Django + Django REST Framework | Proposed |
| T-03 | Database | PostgreSQL | Proposed |
| T-04 | Architecture style | Modular monolith with separate frontend and backend | Proposed |
| T-05 | API style | Versioned REST API | Proposed |
| T-06 | Initial file storage | Local filesystem behind a storage abstraction | Proposed |
| T-07 | Initial document formats | Text-based PDF and XLSX | Proposed |
| T-08 | Initial extraction strategy | Deterministic parsing and normalization | Proposed |
| T-09 | Initial processing execution | Synchronous processing for small supported documents | Proposed |
| T-10 | Field provenance | Categories `extracted`, `suggested`, and `human_confirmed` only. Source references, normalization, processing attempts, actors, and timestamps are metadata, not provenance categories | Proposed |
| T-11 | Authentication | Required before shared or hosted use | Proposed |
| T-12 | Initial export | Backend-generated demonstration CSV | Proposed |
| T-13 | Automated testing | Backend, frontend, and integration tests | Proposed |

The detailed rationale and architecture are maintained in `docs/13_ARCHITECTURE_DECISIONS.md`.

A technical decision becomes approved only when the Product Owner explicitly accepts it and the architecture document is updated accordingly.

---

## 6. Implementation contracts still requiring definition

These questions are not necessarily long-term product unknowns. They are concrete technical contracts required to implement the synthetic prototype.

| ID | Contract | Required output | Target phase |
|---|---|---|---|
| I-01 | Initial domain model | Entity fields, relationships, constraints | Phase 0 |
| I-02 | Order state machine | States, allowed transitions, rejection rules | Phase 0 |
| I-03 | Document state machine | Processing states, retries, failure behavior | Phase 0 |
| I-04 | Field provenance | Storage representation and correction preservation | Phase 0 |
| I-05 | API contracts | Initial request and response schemas | Phase 0 |
| I-06 | Synthetic PDF layout | Reproducible input fixture and expected extraction | Phase 0 |
| I-07 | Synthetic XLSX layout | Reproducible workbook and expected extraction | Phase 0 |
| I-08 | Field dictionary | Names, types, normalization, required-field policy | Phase 0 |
| I-09 | Demonstration CSV | Column order, delimiter, encoding, formatting | Phase 0 |
| I-10 | File limits | Allowed extensions, maximum size, failure behavior | Phase 1 / Phase 5 |
| I-11 | Processing limits | Timeout and retry behavior | Phase 6 |
| I-12 | Authentication scope | Minimum user and permission model | Phase 0 / Phase 12 |

No implementation subphase should invent missing contract details.

---

## 7. Customer pilot decisions

These decisions require actual customer evidence.

| ID | Decision / unknown | Evidence required |
|---|---|---|
| L-01 | First customer's ERP | Confirmed ERP name and import requirements |
| L-02 | Customer-specific CSV format | Sample file and field mapping |
| L-03 | Real document coverage | Representative anonymised PDF/XLSX orders |
| L-04 | Extraction accuracy target | Ground-truth dataset and agreed metrics |
| L-05 | Customer catalogue structure | Real catalogue and identifier examples |
| L-06 | Hosting location | Customer and legal requirements |
| L-07 | Data retention and deletion | Approved retention policy |
| L-08 | External AI/OCR processing | Explicit customer approval and suitable data-processing arrangements |
| L-09 | User roles | Actual operator and approver responsibilities |
| L-10 | Operational support | Agreed support and incident process |
| L-11 | Commercial model | Buyer feedback, measured value, and willingness to pay |

These decisions must be resolved before the corresponding pilot capability is enabled.

---

## 8. Key risks

### R-01 — False-positive extraction

A plausible but incorrect value can cause an incorrect customer order.

**Mitigation:**

- Preserve source references.
- Display uncertain fields.
- Require human confirmation.
- Validate before approval.
- Never invent missing values.

### R-02 — Product matching ambiguity

Customer descriptions and product codes may not map cleanly to an internal catalogue.

**Mitigation:**

- Start with exact identifiers.
- Keep ambiguous matches unresolved.
- Require employee confirmation.
- Preserve customer-specific mappings.

### R-03 — Document variability

Supporting many document layouts may turn the product into a collection of customer-specific integrations.

**Mitigation:**

- Start with a narrow synthetic scope.
- Validate layouts with real samples.
- Measure coverage before expanding.
- Keep unsupported formats explicit.

### R-04 — ERP import friction

CSV may not be a standard or sufficient integration mechanism for every customer.

**Mitigation:**

- Keep ERP posting out of the initial MVP.
- Validate CSV import requirements during discovery.
- Treat customer-specific export as a separate contract.

### R-05 — Data protection

Customer orders may contain commercially sensitive or personal data.

**Mitigation:**

- Use synthetic data during development.
- Restrict file access.
- Define retention and deletion.
- Review hosting and processing before pilot.
- Do not send real documents to external AI services without approval.

### R-06 — Weak willingness to pay

Time savings may not justify a standalone product.

**Mitigation:**

- Measure the existing workflow.
- Identify the economic buyer.
- Quantify time and error reduction.
- Test willingness to pay before building broad functionality.

### R-07 — Scope expansion

Adding inbox integration, ERP connectors, OCR, and SaaS infrastructure too early can delay the first useful product.

**Mitigation:**

- Enforce MVP boundaries.
- Require evidence for scope changes.
- Keep deferred capabilities outside implementation tasks.

### R-08 — Technical overengineering

Premature infrastructure may consume time without improving the initial product.

**Mitigation:**

- Use a modular monolith.
- Start with synchronous processing.
- Avoid microservices and queues until justified.
- Introduce dependencies only when needed.

### R-09 — Data provenance failure

Reprocessing may overwrite manual corrections or make it impossible to explain where a value came from.

**Mitigation:**

- Define provenance before implementing extraction.
- Preserve processing attempts.
- Track corrections.
- Test reprocessing against human-confirmed values.

---

## 9. Decision-making rules

1. Do not convert hypotheses into requirements without evidence.
2. Do not resolve customer-specific questions using synthetic examples alone.
3. Do not change the approved architecture silently.
4. Record material decisions in this document or the architecture decision record.
5. Identify the impact of a decision on scope, data, security, and implementation.
6. If a decision blocks the current subphase, stop and request Product Owner input.
7. If a decision does not block the current subphase, document it and continue within the approved scope.
8. Revisit deferred decisions only when new evidence or a concrete requirement justifies doing so.

---

## 10. Current decision status

| Area | Status |
|---|---|
| Product concept | Documented hypothesis |
| Target vertical | Open |
| Economic buyer | Open |
| Customer workflow | Requires discovery |
| Technical stack | Proposed, pending approval |
| Domain model | Requires Phase 0 contract |
| Order lifecycle | Requires Phase 0 contract |
| Field provenance | Requires Phase 0 contract |
| API contracts | Requires Phase 0 contract |
| Synthetic document layouts | To be defined |
| Demonstration CSV | To be defined |
| Customer-specific ERP format | Open |
| Hosting and retention | Open for pilot |
| Real customer data | Not authorised |
| External AI processing | Not authorised |
| Customer pilot | Not authorised |

---

## 11. Immediate priorities

The immediate priorities are:

1. Approve or revise the proposed technology stack.
2. Finalize the initial domain model.
3. Define order and document state machines.
4. Define field provenance and correction preservation.
5. Define API contracts.
6. Create synthetic PDF and XLSX fixtures.
7. Define the demonstration CSV contract.
8. Keep customer-specific questions open until discovery provides evidence.

**Development rule:** Only decisions required for the current implementation phase must block progress. Product and pilot unknowns remain visible without unnecessarily blocking the synthetic prototype.

**Current status:** Active decision register. Technical decisions remain subject to explicit Product Owner approval.