# Development Plan — Order Desk

**Document status:** Initial roadmap for discovery and staged delivery  
**Version:** 0.1  
**Date:** 5 December 2026

> This is a gated plan, not an instruction to start implementation. Dates, estimates, and technology choices are intentionally not fixed until discovery produces evidence.

## 1. Product objective

Validate and, if justified, build a narrow tool that helps a B2B distributor turn incoming customer order documents into structured order drafts that an employee can review and approve before exporting to the existing order-entry process.

The plan deliberately separates **business validation**, **technical feasibility**, **MVP implementation**, and **pilot evaluation**. Passing one stage does not automatically authorize the next.

## 2. Phase overview

| Phase | Name | Main outcome | Implementation? |
|---|---|---|---|
| 0 | Repository & documentation baseline | Shared project rules and initial product documents | No |
| 1 | Project Intake | Approved problem, ICP, user, workflow, and MVP boundary | No |
| 2 | Market & customer discovery | Evidence from target customers and real workflows | No |
| 3 | Technical feasibility | Extraction/matching benchmark using approved sample data | Limited experiment only |
| 4 | Product & technical specification | Approved UX, architecture, data contracts, and test strategy | No production build |
| 5 | MVP implementation | Narrow pilot-ready application | Yes |
| 6 | Pilot readiness & hardening | Secure, measurable, customer-approved pilot release | Yes |
| 7 | Pilot execution & evaluation | Evidence-based continue / revise / stop decision | Operational use |

## 3. Detailed phases and gates

### Phase 0 — Repository and documentation baseline

**Status:** Initial baseline committed.

Deliverables:
- `README.md`;
- product brief;
- proposed MVP scope;
- primary workflow;
- customer and market hypotheses;
- provisional technical direction;
- validation plan;
- open decisions;
- glossary;
- AI instructions;
- development plan.

Exit criteria:
- required documents exist and cross-reference consistently;
- assumptions are visibly labelled;
- repository workflow and contribution rules are understood.

No application code is required in this phase.

### Phase 1 — Project Intake

Objective: turn the broad concept into a specific, testable product definition.

Activities:
1. Review and challenge the current problem hypothesis.
2. Select the initial customer segment to investigate.
3. Define the daily user, buyer, and likely blocker.
4. Map the current order-processing workflow.
5. Identify the most expensive or error-prone step.
6. Agree the first supported intake path and document types as hypotheses.
7. Define what the first demonstrator must prove.
8. Confirm explicit non-goals.

Deliverables:
- `PROJECT_INTAKE.md`;
- refined `PRODUCT_BRIEF.md`;
- approved problem statement;
- initial ICP;
- one primary workflow;
- draft MVP boundary;
- prioritised assumptions and questions.

Exit gate:
- user explicitly approves the Project Intake and the problem worth validating.

### Phase 2 — Market and customer discovery

Objective: establish whether the problem is frequent, costly, and commercially meaningful for a reachable customer segment.

Activities:
- build a qualified prospect list;
- conduct 10–15 discovery interviews as an initial target;
- document actual order channels, formats, volumes, handling time, and error cases;
- identify ERP systems and existing workarounds;
- request anonymised example documents with permission;
- investigate existing tools and alternatives;
- test willingness to sponsor a pilot.

Deliverables:
- interview notes and evidence log;
- competitor / alternative analysis;
- refined ICP and vertical choice;
- quantified baseline where customers can provide it;
- pilot candidate shortlist;
- updated risks and open decisions.

Exit gate:
- repeated pain is supported by customer evidence;
- at least one credible pilot path exists, or the hypothesis is revised/stopped.

Interview-count targets are activity goals, not proof of demand.

### Phase 3 — Technical feasibility experiment

Objective: determine whether representative customer documents can be transformed into accurate structured drafts with an acceptable amount of human correction.

Prerequisites:
- customer permission and appropriate anonymisation;
- sample documents and catalogue data;
- agreed ground-truth examples;
- data-flow review before any external AI processing.

Activities:
1. Create manually verified ground truth.
2. Inspect native PDF text and spreadsheet structure.
3. Evaluate OCR only where scans require it.
4. Benchmark deterministic extraction and parsing.
5. Evaluate LLM assistance only for cases that need it.
6. Test catalogue matching and ambiguity handling.
7. Record field-level errors, failure modes, processing time, and estimated cost.
8. Estimate remaining human review effort.

Deliverables:
- feasibility report;
- sample dataset description (without exposing customer-sensitive data);
- extraction/matching results;
- recommended technical approach;
- revised MVP scope and risks.

Exit gate:
- feasibility is sufficient for a narrow pilot, or the team revises/stops the concept.

Do not build the full application to answer a question that a small experiment can answer.

### Phase 4 — Product and technical specification

Objective: convert validated requirements into an implementation-ready specification.

Documents to prepare and approve:
- `PROJECT_SPEC.md`;
- `DEVELOPMENT_PLAN.md` (updated with approved milestones);
- `ARCHITECTURE.md`;
- `API_INTEGRATION.md`;
- `DATA_MODEL.md`;
- `UI_UX_SPEC.md`;
- `TESTING_PLAN.md`;
- `SECURITY_AND_DATA_PROTECTION.md`;
- `AI_INSTRUCTIONS.md` (updated if project conventions change).

Activities:
- define roles and permissions appropriate to the pilot;
- define order and line-item schemas;
- define processing states and transitions;
- define validation and approval rules;
- define export schema and failure handling;
- choose stack and hosting based on evidence;
- define data retention, deletion, and external AI provider data flows;
- define acceptance criteria and test cases.

Exit gate:
- user approves the specification, MVP scope, architecture, and implementation plan.

### Phase 5 — MVP implementation

Objective: deliver only the approved workflow for the first pilot customer.

Indicative implementation sequence (subject to approved architecture):
1. Project scaffold, configuration, and deployment skeleton.
2. Data model and intake record lifecycle.
3. File upload and secure file storage.
4. PDF/XLSX parsing for the agreed sample formats.
5. Normalized order schema and validation.
6. Catalogue import and deterministic matching.
7. AI-assisted handling for validated difficult cases, if needed.
8. Review UI with source document, corrections, and uncertainty indicators.
9. Explicit approval and audit trail.
10. Customer-specific CSV export.
11. Error handling, logging, and operational visibility.

Rules:
- one subphase at a time;
- no speculative ERP integration;
- no autonomous order posting;
- no scope expansion without approval;
- verify each subphase before proceeding.

Exit gate:
- agreed acceptance criteria pass;
- known limitations are documented;
- pilot workflow can be demonstrated end to end with approved test data.

### Phase 6 — Pilot readiness and hardening

Objective: ensure the product is safe and operationally ready for the agreed customer pilot.

Checklist:
- authentication and access boundaries;
- secrets and environment configuration;
- file access and retention/deletion;
- error handling and recovery;
- auditability of human corrections and approvals;
- backup and restore expectations;
- monitoring appropriate to pilot scale;
- data-processing terms and customer approval;
- documented operator workflow;
- CSV compatibility with the customer's agreed process;
- pilot support and rollback plan.

Exit gate:
- customer and product owner approve pilot readiness.

### Phase 7 — Pilot execution and evaluation

Objective: measure whether Order Desk improves the real workflow and merits further investment.

Measure:
- time per order before and with Order Desk;
- header-field extraction correctness;
- line-item extraction correctness;
- correct catalogue match rate;
- manual correction/review time;
- blocking failure rate;
- operator trust and usability;
- cost per processed order;
- buyer willingness to continue paying.

Deliverables:
- pilot results report;
- customer feedback;
- updated unit economics and pricing hypothesis;
- product backlog based on observed evidence;
- decision: continue, revise, expand to one adjacent workflow, or stop.

## 4. Cross-phase controls

These apply throughout the project:

- **Product scope:** only the current approved phase is actionable.
- **Evidence:** mark statements as fact, customer observation, hypothesis, or unknown.
- **Human approval:** no order export before explicit employee approval.
- **Data safety:** no real customer data in external services without approved data handling.
- **Quality:** review actual diffs and test evidence; do not rely only on AI summaries.
- **Git:** user commits and pushes unless explicitly delegated.
- **Deployment:** requires explicit user approval.
- **Documentation:** update the source documents when a material decision changes.
- **No false completion claims:** report only checks and actions actually performed.

## 5. Current project status

| Area | Status |
|---|---|
| Repository | Created; initial documentation committed |
| Product hypothesis | Drafted; not validated |
| MVP scope | Proposed; not approved |
| Target vertical | Open |
| Customer interviews | Not yet completed |
| Real sample documents | Not yet obtained |
| Technical feasibility | Not yet tested |
| Architecture | Provisional only |
| Cursor implementation | Not authorised |
| Production code | Not started |
| Deployment | Not authorised |

## 6. Immediate next action

Start **Phase 1 — Project Intake** with a focused discussion. Do not generate application code or connect Cursor for implementation until the user approves the problem definition and the next validation steps.
