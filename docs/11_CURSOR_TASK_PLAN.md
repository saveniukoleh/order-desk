# Order Desk — Product Discovery and Approval Task Plan

**Version:** 1.1  
**Purpose:** Track customer discovery, product decisions, validation, and approval gates.

This file is not the coding task plan. Application implementation order is only in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.

Phase 0 in this file is the product-hypothesis review. It is not Phase 0 of the application plan. The application plan's specification baseline is already recorded in `docs/13_ARCHITECTURE_DECISIONS.md`.

## 1. Relationship to the application development plan

This document does not contain the application implementation checklist.

The technical development sequence is maintained exclusively in:

`docs/12_APPLICATION_DEVELOPMENT_PLAN.md`

This document tracks:
- customer discovery;
- market validation;
- workflow evidence;
- technical feasibility using approved samples;
- product decisions;
- pilot approval.

The two plans are complementary:

- `11_CURSOR_TASK_PLAN.md` — what must be learned, validated, and approved.
- `12_APPLICATION_DEVELOPMENT_PLAN.md` — what must be implemented in the application.

## 2. Task statuses

Use these statuses:

- `NOT STARTED` — not started.
- `READY` — can be started.
- `IN PROGRESS` — currently being worked on.
- `IN REVIEW` — awaiting review.
- `APPROVED` — accepted.
- `BLOCKED` — cannot proceed until a dependency is resolved.
- `DEFERRED` — intentionally postponed.
- `CANCELLED` — no longer required.

Only the Product Owner may approve product decisions and change approval-gate outcomes.

## 3. Phase 0 — Initial product baseline

**Goal:** Establish a shared understanding of the initial product hypothesis and its boundaries.

- [ ] OD-0.1 — Review the initial product hypothesis
- [ ] OD-0.2 — Confirm the proposed first user workflow
- [ ] OD-0.3 — Review proposed MVP boundaries
- [ ] OD-0.4 — Record unresolved product assumptions
- [ ] OD-0.5 — Confirm the initial prototype scope

**Exit criteria:**
- The initial prototype purpose is understood.
- The proposed workflow is documented.
- Unverified assumptions remain explicitly labelled.
- The Product Owner approves the initial prototype scope.

**Current status:** READY

## 4. Phase 1 — Customer discovery

**Goal:** Determine whether the proposed problem exists in a sufficiently narrow customer segment.

- [ ] OD-1.1 — Compare the candidate verticals
- [ ] OD-1.2 — Define the initial ideal customer profile
- [ ] OD-1.3 — Prepare the customer interview guide
- [ ] OD-1.4 — Identify qualified prospect companies
- [ ] OD-1.5 — Conduct discovery interviews
- [ ] OD-1.6 — Document current order-processing workflows
- [ ] OD-1.7 — Summarise evidence and objections

**Activity targets:**
- 10–15 discovery interviews.
- 50–100 qualified prospect companies identified.
- 5–10 demonstrations of a workflow concept.

These are research activity targets, not proof of market demand.

**Exit criteria:**
- A candidate beachhead vertical is selected or the original hypothesis is revised.
- The current order-processing workflow is understood.
- Recurring manual work and its consequences are documented.
- Important objections and alternative solutions are recorded.

**Current status:** NOT STARTED

## 5. Phase 2 — Workflow and data validation

**Goal:** Understand the real documents, catalogue structures, and operational requirements.

- [ ] OD-2.1 — Obtain permission to inspect representative sample documents
- [ ] OD-2.2 — Identify supported document formats
- [ ] OD-2.3 — Review representative PDF and XLSX layouts
- [ ] OD-2.4 — Identify mandatory order-header fields
- [ ] OD-2.5 — Identify mandatory line-item fields
- [ ] OD-2.6 — Review product catalogue and SKU mapping requirements
- [ ] OD-2.7 — Document exception and correction scenarios
- [ ] OD-2.8 — Identify the customer's expected CSV/import format

**Exit criteria:**
- Representative samples are available with appropriate permission.
- Required fields and exception cases are documented.
- Catalogue structure is understood sufficiently for a controlled feasibility test.
- The expected export format is known or its remaining uncertainty is documented.

**Current status:** BLOCKED until suitable samples and permissions are available.

## 6. Phase 3 — Technical feasibility

**Goal:** Verify whether the proposed workflow can be implemented reliably on representative data.

- [ ] OD-3.1 — Define manually verified ground-truth examples
- [ ] OD-3.2 — Evaluate PDF text and table extraction
- [ ] OD-3.3 — Evaluate XLSX parsing
- [ ] OD-3.4 — Evaluate order-field normalization
- [ ] OD-3.5 — Evaluate deterministic catalogue matching
- [ ] OD-3.6 — Identify cases requiring OCR or AI
- [ ] OD-3.7 — Measure extraction and matching errors
- [ ] OD-3.8 — Estimate remaining human review effort
- [ ] OD-3.9 — Record feasibility findings and technical limitations

**Exit criteria:**
- Results are compared against manually verified data.
- Extraction and matching errors are documented.
- Uncertain cases are identified rather than hidden.
- The Product Owner can make an informed feasibility decision.

**Current status:** BLOCKED until approved representative samples are available.

## 7. Phase 4 — Product and pilot definition

**Goal:** Define the narrowest commercially meaningful pilot.

- [ ] OD-4.1 — Select the initial customer segment
- [ ] OD-4.2 — Confirm the pilot workflow
- [ ] OD-4.3 — Agree supported document formats
- [ ] OD-4.4 — Agree required order fields and validation rules
- [ ] OD-4.5 — Agree catalogue matching requirements
- [ ] OD-4.6 — Agree the CSV export format
- [ ] OD-4.7 — Define pilot success metrics
- [ ] OD-4.8 — Review data protection and hosting requirements
- [ ] OD-4.9 — Prepare a pilot offer
- [ ] OD-4.10 — Obtain explicit Product Owner approval for pilot scope

**Exit criteria:**
- A specific customer workflow is defined.
- Technical and operational requirements are documented.
- Pilot measurements and acceptance criteria are agreed.
- Data handling and responsibilities are understood.
- Pilot scope is explicitly approved.

**Current status:** BLOCKED pending discovery and feasibility results.

## 8. Phase 5 — Commercial validation

**Goal:** Determine whether customers are willing to pay for the proposed outcome.

- [ ] OD-5.1 — Identify potential pilot sponsors
- [ ] OD-5.2 — Present the proposed workflow and prototype
- [ ] OD-5.3 — Collect feedback on the value proposition
- [ ] OD-5.4 — Test willingness to pay
- [ ] OD-5.5 — Prepare concrete pilot proposals
- [ ] OD-5.6 — Record objections and purchasing requirements
- [ ] OD-5.7 — Evaluate commercial evidence

**Exit criteria:**
- There is documented evidence of buyer interest or lack of interest.
- Pricing assumptions are tested rather than treated as facts.
- A decision is made to proceed, revise, or stop.

**Current status:** NOT STARTED


## 9. Approval gates

The canonical approval and authorisation model is defined in:

`docs/10_DEVELOPMENT_PLAN.md` — Section 7: Approval gates.

This document does not introduce separate Gate definitions. The following is a concise reference to the canonical gates.

### Gate A — Synthetic prototype development authorisation

**Status: Authorised by the Product Owner for synthetic-data development.**

Permits local application development and testing with synthetic data within the approved prototype scope.

The local architecture baseline is approved in `docs/13_ARCHITECTURE_DECISIONS.md`. Application Phase 1 is complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. Phase 2 has started at subphase 2.1 only. That subphase is not accepted. Task 2.1.5 is blocked. Subphase 2.2 is not started. This discovery file's own Phase 0 remains a separate product-review checklist and does not block application work.

### Gate B — Real customer data authorisation

Required before using real or anonymised customer documents, catalogues, or other customer-provided operational data.

Appropriate permissions, data-handling safeguards, and Product Owner approval are required.

### Gate C — External AI/OCR processing authorisation

Required before sending customer document content to an external AI, OCR, or document-processing provider.

The provider, data flow, permissions, retention, and safeguards must be reviewed and approved.

### Gate D — Functional MVP acceptance

The Product Owner reviews and explicitly accepts the implemented functional MVP against the agreed application scope and acceptance criteria.

MVP acceptance does not authorise a customer pilot or production deployment.

### Gate E — Customer pilot authorisation

Required before starting a controlled pilot with a specific customer.

The pilot workflow, customer permissions, representative data, success metrics, export expectations, and data-handling arrangements must be agreed and approved.

### Gate F — Production deployment authorisation

Required before production deployment or routine operational use.

Security, infrastructure, authentication, monitoring, backup and recovery, retention, operational ownership, and deployment procedures must be reviewed and explicitly approved.

### Gate rules

- Gate definitions must remain consistent with `docs/10_DEVELOPMENT_PLAN.md`.
- Passing one gate does not automatically pass another.
- Gates B and C are separate authorisations and may both be required for a given data flow.
- Gate A authorises synthetic-data development only. The local architecture baseline is approved in `docs/13_ARCHITECTURE_DECISIONS.md`.
- Application Phase 0 in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` was the specification checkpoint. That specification is recorded. Discovery Phase 0 in this file is a different checklist.
- Only the Product Owner may approve gate outcomes.
- Any change to a gate definition must first be made in `docs/10_DEVELOPMENT_PLAN.md` and then reflected in this reference.

## 10. Evidence and decision log

Record material findings and decisions with:

- Date.
- Task ID or decision ID.
- Source of evidence.
- Customer role or source type, where appropriate.
- Observation or decision.
- Confidence and remaining uncertainty.
- Consequences for product scope or implementation.

Distinguish:
- Verified fact.
- Direct customer observation.
- Hypothesis.
- Unknown.

Do not turn assumptions into requirements without recording the evidence and decision.

## 11. Current project snapshot

**Product hypothesis:** B2B order intake with deterministic document parsing. External AI is not part of the local MVP.

**Primary geography:** Germany / DACH.

**Target vertical:** Not yet validated.

**Initial workflow:** PDF/XLSX upload → extraction → catalogue matching → review → approval → CSV export.

**Application development plan:** `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.

**Local technical baseline:** Approved in `docs/13_ARCHITECTURE_DECISIONS.md`.

**Next application task:** 2.1.5 in the application development plan. Verify migration apply and rollback for subphase 2.1. Tasks 2.1.1–2.1.4 are in review and are not accepted. Task 2.1.5 is blocked until a dedicated local PostgreSQL database can be used. Phase 1 is complete. Subphase 2.2 is not started. The frontend calls `GET /api/v1/health/` through the Vite development proxy. The backend application exposes only that endpoint.

**Real customer data:** Not authorised by default.

**External AI processing:** Not authorised by default.

**Production deployment:** Not authorised.

The project may develop a synthetic-data prototype while customer discovery continues. Prototype progress must not be represented as proof of market demand or pilot readiness.