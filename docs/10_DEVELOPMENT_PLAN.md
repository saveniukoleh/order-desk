

# Order Desk — Strategic Development Roadmap

**Version:** 2.0  
**Date:** 5 December 2026  
**Status:** Active roadmap  
**Primary implementation plan:** `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`

## 1. Purpose

This document defines the strategic delivery roadmap for Order Desk.

It separates three different outcomes:

1. **Technical prototype** — a working application demonstrated with synthetic data.
2. **Functional MVP** — a complete, reliable order-processing workflow within an explicitly defined scope.
3. **Customer pilot readiness** — the additional product, security, operational, and customer-specific requirements needed before processing real customer data.

The technical prototype may be developed while customer discovery continues. Prototype progress must never be presented as proof of customer demand, commercial viability, or production readiness.

The detailed implementation sequence, subphases, task checklists, and acceptance criteria are maintained exclusively in:

`docs/12_APPLICATION_DEVELOPMENT_PLAN.md`

## 2. Product objective

Order Desk is a B2B order-intake workspace for distributors and wholesalers. The local MVP uses deterministic parsing. External AI and OCR are not part of that MVP.

The product hypothesis is that employees spend significant time transferring order information from incoming PDF and Excel documents into existing business systems.

Order Desk aims to convert supported documents into structured order drafts that employees can inspect, correct, and explicitly approve before exporting them to the existing ERP workflow.

The ERP remains the system of record.

The initial product must prioritise correctness, transparency, and human control over automation coverage.

## 3. Delivery targets

### 3.1 Technical prototype

**Objective:** demonstrate the complete technical workflow using synthetic documents and synthetic catalogue data.

Expected capabilities:

- application frontend and backend;
- persistent database;
- order list and order details;
- synthetic order creation and document upload;
- original document storage and inspection;
- initial PDF text and XLSX parsing;
- structured order header and line items;
- deterministic catalogue matching;
- visible missing and ambiguous values;
- employee correction workflow;
- explicit approval;
- controlled CSV generation and download;
- basic processing-error visibility;
- automated tests for critical business rules.

Prototype constraints:

- synthetic data only;
- no external AI processing;
- no real customer documents or catalogues;
- no direct ERP integration;
- no autonomous order approval or posting;
- no claim that extraction accuracy is suitable for real customer operations.

**Completion condition:** the main workflow can be demonstrated end to end with synthetic data, and critical business rules are covered by tests.

### 3.2 Functional MVP

**Objective:** provide a stable, narrow implementation of the order-processing workflow.

Expected capabilities:

- supported document formats and layouts are explicitly defined;
- document intake and processing lifecycle are reliable;
- extracted values retain their source and provenance;
- catalogue and customer-specific mappings are supported where required;
- uncertain values remain visible;
- employees can inspect the original source and correct extracted data;
- human corrections are not silently overwritten;
- invalid orders cannot be approved;
- unapproved orders cannot be exported;
- approval and correction history is recorded;
- the agreed export format is generated consistently;
- processing failures can be diagnosed and recovered from;
- the application has appropriate authentication for its intended usage.

The exact mandatory fields, supported layouts, and CSV structure must be based on documented requirements. Until a pilot customer provides those requirements, the prototype may use a clearly labelled demonstration contract.

### 3.3 Customer pilot readiness

**Objective:** prepare the application for a controlled pilot with a specific customer.

Additional prerequisites:

- customer-approved workflow and supported document layouts;
- permission to process representative customer documents;
- agreed catalogue and customer-SKU mapping rules;
- manually verified ground-truth examples;
- agreed mandatory fields and validation rules;
- customer-approved CSV schema and import expectations;
- authentication and access boundaries;
- approved hosting region and data-processing arrangements;
- retention and deletion procedures;
- backup and recovery expectations;
- documented operational monitoring and failure handling;
- review of external subprocessors and AI data flows, if applicable;
- agreed pilot success metrics;
- explicit Product Owner and customer approval.

A completed prototype or functional MVP does not automatically satisfy these requirements.

## 4. Strategic delivery phases

The phases below define the overall sequence. Detailed tasks and acceptance criteria belong in the application development plan.

| Phase | Name | Main outcome | Target |
|---|---|---|---|
| 0 | Product and technical baseline | Consistent documentation and approved initial architecture | Before implementation |
| 1 | Application foundation | Runnable frontend, backend, database, and development environment | Prototype |
| 2 | Domain model and workflow | Defined order model, document lifecycle, states, and validation contracts | Prototype |
| 3 | Order workspace | Real API-backed order list and order details | Prototype |
| 4 | Review and correction | Editable order data, warnings, and provenance | Prototype |
| 5 | Document intake and source inspection | Upload, storage, document retrieval, and source preview | Prototype |
| 6 | Deterministic extraction | Initial PDF/XLSX parsing for synthetic layouts | Prototype |
| 7 | Catalogue and customer mapping | Deterministic product matching and visible ambiguity | Prototype |
| 8 | Approval and audit | Validated approval workflow and correction history | Prototype / MVP |
| 9 | CSV export | Approved-order export using a documented schema | Prototype / MVP |
| 10 | End-to-end quality | Workflow regression, failure handling, and critical tests | MVP |
| 11 | Operational controls | Logging, deletion behaviour, and technical safeguards | MVP |
| 12 | Authentication and access | Authentication and access boundaries appropriate to deployment | MVP / Pilot |
| 13 | Pilot readiness | Customer-specific requirements, security, and operational approval | Pilot |
| 14 | Optional AI and OCR evaluation | Evidence-based evaluation of additional extraction methods | Separate decision |

The phase order may be refined when architecture decisions or implementation evidence justify it. Any change must preserve the core workflow and release gates.

## 5. Product and technical principles

These principles apply to every phase.

### 5.1 Human control

- Every order requires explicit human approval before export.
- The application must not silently approve or submit orders.
- Missing and ambiguous values must remain visible.
- Employees must be able to inspect the original source document.
- Human-confirmed values must be distinguishable from extracted or suggested values.

### 5.2 Data correctness

- Never invent a customer, product, SKU, quantity, unit, price, or delivery date.
- Never silently convert an uncertain value into a confirmed value.
- Validate extracted data against explicit schemas and business rules.
- Preserve the original source and relevant extraction evidence.
- Reprocessing must not silently overwrite human corrections.

### 5.3 Scope control

The initial product is not intended to become a complete ERP, CRM, WMS, procurement platform, or autonomous order-processing agent.

The following are outside the initial scope unless new evidence and explicit approval justify them:

- direct ERP posting or integration;
- automatic email inbox monitoring;
- multi-tenant self-service SaaS;
- complex enterprise permission management;
- procurement and supplier workflows;
- inventory management;
- CRM functionality;
- customer communication automation;
- mobile applications;
- broad support for arbitrary document layouts.

### 5.4 Data protection

- Initial implementation uses synthetic data.
- Real customer documents require explicit permission and an approved data-handling approach.
- External AI providers must not receive customer documents without a separate approval of provider, data flow, permissions, and safeguards.
- Application logs must not expose document contents or unnecessary personal and commercial data.
- Secrets must remain outside source control.
- Retention and deletion behaviour must be defined before a customer pilot.

### 5.5 Engineering quality

- Build a small, understandable application rather than premature enterprise infrastructure.
- Prefer vertical slices that connect frontend, backend, persistence, and business behaviour.
- Define core data contracts before building dependent UI.
- Add tests alongside critical business rules.
- Review actual code diffs and check results.
- Do not mark work accepted based only on a Cursor completion report.
- Keep implementation tasks independently reviewable.

## 6. Customer discovery and implementation can run in parallel

The project has two parallel workstreams.

### Workstream A — Product discovery

Maintained in `docs/11_CURSOR_TASK_PLAN.md`.

It includes:

- comparing candidate verticals;
- identifying users, buyers, and blockers;
- conducting discovery interviews;
- understanding existing order-entry workflows;
- obtaining permission to inspect representative documents;
- identifying mandatory fields and exception cases;
- validating catalogue and customer-specific SKU requirements;
- agreeing CSV expectations;
- evaluating commercial interest and pilot feasibility.

### Workstream B — Synthetic-data application development

Maintained in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.

It includes:

- application foundation;
- data model and API;
- order workspace;
- document upload and source inspection;
- deterministic parsing;
- catalogue matching;
- review and correction;
- approval and audit;
- CSV export;
- tests and operational controls.

The two workstreams inform each other, but neither substitutes for the other.

Implementation must not assume that synthetic demonstration rules are confirmed customer requirements.


## 7. Approval gates

The following gates are the canonical release and authorisation model for Order Desk. Other project documents must reference these definitions and must not introduce competing Gate A–F meanings.

Passing one gate does not automatically pass any other gate.

### Gate A — Synthetic prototype development authorisation

**Status: Authorised by the Product Owner for synthetic-data development.**

This authorisation permits development and testing of a local technical prototype using synthetic data.

Permitted:
- application code development;
- local development environment;
- synthetic PDF/XLSX documents;
- synthetic customer, product, and catalogue records;
- local or approved development database;
- deterministic extraction and matching experiments;
- demonstration CSV generation.

Not permitted:
- real customer documents or catalogues;
- external AI processing of customer content;
- customer-facing deployment;
- production use;
- claims that extraction accuracy, market demand, or commercial viability have been validated.

**Important:** Gate A is a scope and data-use authorisation. The local architecture and implementation contracts are approved in `docs/13_ARCHITECTURE_DECISIONS.md`. Phase 1 is complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. Phase 2 has started at subphase 2.1 only. That subphase is not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked. Subphase 2.2 is not started. Gate A still does not authorise real customer data, external AI or OCR, a pilot, or production.

### Gate B — Real customer data authorisation

Required before using real or anonymised customer documents, catalogues, or other customer-provided operational data.

Prerequisites:
- appropriate customer permission;
- documented purpose and processing scope;
- review of personal and commercially sensitive information;
- approved access, storage, and deletion controls;
- defined handling of backups and logs;
- approval of any transfer to external services.

Passing Gate B does not authorise external AI processing or a customer pilot.

### Gate C — External AI/OCR processing authorisation

Required before sending customer document content to an external AI, OCR, or document-processing provider.

Prerequisites:
- a clearly defined use case;
- evaluation of deterministic alternatives;
- identified provider and subprocessors;
- review of retention, training, and data-use policies;
- documented data location and transfer arrangements;
- required customer and Product Owner approvals;
- schema validation and mandatory human review.

Gate C is independent of Gate B's general data authorisation. Both must be satisfied whenever external processing involves customer data.

### Gate D — Functional MVP acceptance

The Product Owner reviews and explicitly accepts the functional MVP.

The review must cover:
- the end-to-end workflow;
- critical business rules and validation;
- extraction and matching limitations;
- correction and approval history;
- export restrictions;
- automated tests and failure handling;
- known defects and unresolved risks.

MVP acceptance confirms that the defined application scope has been implemented. It does not authorise real customer-data processing, a customer pilot, or production deployment.

### Gate E — Customer pilot authorisation

Required before beginning a controlled pilot with a specific customer.

Prerequisites:
- identified pilot customer and responsible contacts;
- customer-approved workflow and requirements;
- permission to use representative documents and catalogue data;
- documented mandatory fields and validation rules;
- agreed customer-specific export/import expectations;
- manually verified ground-truth examples;
- agreed pilot success metrics;
- approved hosting, access, and data-processing arrangements;
- retention, deletion, backup, and incident procedures;
- explicit approval from the Product Owner and required customer representatives.

Gates B and, where applicable, C must also be satisfied before the pilot processes the relevant customer data.

### Gate F — Production deployment authorisation

Required before production deployment or routine operational use.

Prerequisites:
- approved production architecture and infrastructure;
- secure secrets and configuration management;
- authentication and access control;
- backup and recovery procedures;
- monitoring and incident response;
- retention and deletion controls;
- operational ownership and support process;
- deployment and rollback procedures;
- security and data-protection review;
- explicit Product Owner approval.

Passing Gate E does not automatically authorise production deployment.

### Gate interpretation

| Gate | What it authorises | What it does not authorise |
|---|---|---|
| A | Synthetic-data prototype development | Architecture approval, real data, pilot, production |
| B | Approved use of real customer data | External AI processing, pilot, production |
| C | Approved external AI/OCR data processing | Pilot or production by itself |
| D | Acceptance of the functional MVP | Customer-data use, pilot, production |
| E | A defined, controlled customer pilot | General production deployment |
| F | Production deployment and operational use | Unapproved changes to scope or data processing |

### Phase 0 relationship

Phase 0 in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` is the product and technical design baseline for the local synthetic MVP. It is not an application implementation phase, and it is not another release gate.

It records the architecture, domain model, lifecycle rules, provenance, API contracts, extraction assumptions, and demonstration export contract in `docs/13_ARCHITECTURE_DECISIONS.md`.

The Product Owner has approved that local baseline. Phase 0 tasks whose acceptance criteria are met by that documentation are accepted. Phase 0 itself added no application code. Task 0.2.4 is deferred to Phase 1.4. Former task 0.7.6, deletion and retention, is in Phase 11. Neither blocks Phase 1.

Phase 1 is complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. Phase 2 has started at subphase 2.1 only. That subphase is not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked. Subphase 2.2 is not started. Gate A remains the synthetic-data authorisation. Gates B, C, E, and F are not approved, and Gate D is not accepted.

## 8. Indicative implementation horizon

The initial implementation target is approximately **two to four weeks of focused development** for a narrow synthetic-data prototype and a first functional workflow.

This is a planning estimate, not a delivery guarantee.

The actual duration depends on:

- architecture decisions;
- document parsing complexity;
- source preview requirements;
- catalogue matching rules;
- validation and approval behaviour;
- integration and regression issues;
- available development time.

The customer pilot may require additional work after discovery and feasibility results. It must not be forced into the same timeline if customer requirements or data-protection work remain unresolved.

## 9. Progress and reporting

The project must distinguish:

- **Not started**
- **Ready**
- **In progress**
- **In review**
- **Approved**
- **Blocked**
- **Deferred**
- **Cancelled**

A task completed by Cursor is submitted for review, not automatically accepted.

Phase 0 is a documentation baseline. It is complete when its required design tasks are accepted against the approved documents. It does not require application code.

From Phase 1 onward, a phase is complete only when:

1. all required subphases have been implemented;
2. acceptance criteria have been checked;
3. relevant tests and manual checks have been reviewed;
4. the Product Owner has accepted the work;
5. the repository reflects the accepted state.

## 10. Source of truth

- `README.md` — project overview and navigation.
- `docs/02_MVP_SCOPE.md` — product scope and release boundaries.
- `docs/03_PRIMARY_WORKFLOW.md` — primary workflow and business rules.
- `docs/05_TECHNICAL_DIRECTION.md` — provisional technical direction and constraints; not an approved architecture.
- `docs/07_OPEN_DECISIONS.md` — unresolved decisions and decision log.
- `docs/09_AI_INSTRUCTIONS.md` — collaboration and execution rules.
- `docs/10_DEVELOPMENT_PLAN.md` — strategic roadmap and release gates.
- `docs/11_CURSOR_TASK_PLAN.md` — discovery and validation tasks.
- `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` — authoritative technical implementation plan.
- `docs/13_ARCHITECTURE_DECISIONS.md` — approved local technical baseline and implementation contracts. Production architecture is not included.

If documents conflict, stop the affected work, identify the conflict, and resolve it before implementation continues.

## 11. Current project status

| Area | Status |
|---|---|
| Product hypothesis | Documented; market validation ongoing |
| Initial vertical | Not selected |
| Synthetic prototype | Authorised |
| Technical architecture | Approved for the local synthetic MVP. Production architecture is not selected |
| Application code | Frontend shell connected to `GET /api/v1/health/` through the Vite development proxy, a minimal Django backend, PostgreSQL settings, an empty initial migration, and quality checks. Phase 1 is complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. Subphase 2.1 is not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked. Subphase 2.2 is not started |
| Real customer data | Not authorised |
| External AI processing | Not authorised |
| Customer pilot | Not authorised |
| Production deployment | Not authorised |

**Immediate priority:** Phase 1 of `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` is complete. Subphase 2.1 has configured PostgreSQL in the repository, but it is not accepted. Tasks 2.1.1–2.1.4 are in review. The next task is 2.1.5. It is blocked until migration apply and rollback are verified on a dedicated local database. Do not reopen the local contracts in `docs/13_ARCHITECTURE_DECISIONS.md`. Do not start subphase 2.2.

