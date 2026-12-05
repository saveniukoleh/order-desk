
# Cursor Task Plan — Order Desk

**Document status:** Operational task tracker  
**Version:** 0.2  
**Date:** 5 December 2026  
**Companion roadmap:** [`10_DEVELOPMENT_PLAN.md`](10_DEVELOPMENT_PLAN.md)  
**Mandatory rules:** [`09_AI_INSTRUCTIONS.md`](09_AI_INSTRUCTIONS.md)

> This document is an operational plan, not blanket authorisation. Only tasks marked `READY` and explicitly selected by the Product Owner may be executed. Future tasks are intentionally blocked or not started until their prerequisites are met.

## 1. Purpose and relationship to the strategic roadmap

`10_DEVELOPMENT_PLAN.md` describes the strategic sequence and project gates. This file breaks the work into trackable tasks and subphases, records ownership and status, and defines the conditions for authorising each task.

The project has three kinds of work:

- **Product Owner + ChatGPT:** discovery, interviews, market research, evidence assessment, product decisions, and approval of gates.
- **Cursor-assisted documentation/engineering:** bounded repository audits, documentation changes, technical experiments, and implementation tasks when authorised.
- **Joint review:** evaluate evidence, inspect diffs, decide whether acceptance criteria and gates are satisfied.

Cursor is not authorised to conduct autonomous market outreach, invent customer evidence, choose the product vertical, or approve a phase gate.

## 2. Status definitions

| Status | Meaning |
|---|---|
| `NOT STARTED` | Defined but not eligible to execute yet. |
| `BLOCKED` | A named prerequisite or decision prevents execution. |
| `READY` | Prerequisites are satisfied and the Product Owner has authorised the task. |
| `IN PROGRESS` | The user has explicitly started this task with Cursor. |
| `IN REVIEW` | Cursor has reported completion; review is pending. |
| `APPROVED` | Diff and required evidence have been reviewed and accepted. |
| `DEFERRED` | Intentionally postponed. |
| `CANCELLED` | Intentionally removed from the plan. |

Cursor must never change statuses or mark its own work `APPROVED`. Status changes happen after the user shares the actual diff/report and ChatGPT reviews it.

## 3. Operating rules

1. Work on one task/subphase at a time.
2. Do not start a task unless it is `READY` and the Product Owner explicitly selects it.
3. A task's prerequisites must be met; a `READY` label does not override a strategic gate.
4. Cursor must stay within the named task and stop at its stop condition.
5. Do not implement future phases speculatively.
6. The user reviews and commits/pushes; ChatGPT verifies the pushed state when asked.
7. Deployment and external side effects require explicit approval.
8. Keep task prompts small. Target 1–2% Cursor plan usage where practical, ideally below 3%, without sacrificing quality.
9. If new evidence changes the plan, update it deliberately; do not silently expand the current task.

## 4. Current authorised work

### Phase 0 — Repository and documentation baseline

Purpose: establish a reliable, consistent project workspace before discovery work begins.

#### OD-0.1 — Repository documentation baseline audit
- **Owner:** Cursor, then ChatGPT review
- **Status:** `READY`
- **Type:** Read-only audit
- **Prerequisites:** Commit containing this task plan and the updated AI instructions is present on the working branch.
- **Objective:** Inspect the repository documentation and report inconsistencies, missing links, stale references, contradictions, and any accidental implementation authorisation.
- **Allowed:** Read repository files; inspect directory/file names; run lightweight, read-only link/path checks if available.
- **Prohibited:** Modify, create, or delete files; change task statuses; run application scaffolding; install dependencies; contact external services; create code.
- **Acceptance criteria:**
  - All documentation files are enumerated.
  - README links resolve to existing repository paths.
  - Strategic and operational plans are correctly distinguished.
  - Product hypotheses and provisional technical decisions are not presented as approved facts.
  - No document implies that application implementation is currently authorised.
  - Findings are classified as blocking, important, or minor, with exact file/section references.
- **Verification:** Read-only inspection only. Do not install packages or run builds.
- **Stop condition:** Return the audit report and stop. Do not fix findings or begin OD-0.2.
- **Final report:** Follow `09_AI_INSTRUCTIONS.md`.

#### OD-0.2 — Resolve documentation audit findings
- **Owner:** ChatGPT + Product Owner; Cursor may implement approved edits
- **Status:** `NOT STARTED`
- **Prerequisites:** OD-0.1 reviewed; specific corrections approved.
- **Objective:** Apply only the individually approved documentation corrections.
- **Acceptance criteria:** Each approved finding is resolved; no unrelated edits; links and terminology remain consistent.
- **Note:** A separate focused prompt must define the exact files and corrections. Do not start automatically.

#### OD-0.3 — Confirm project operating baseline
- **Owner:** Product Owner + ChatGPT
- **Status:** `NOT STARTED`
- **Type:** Project governance checkpoint
- **Prerequisites:** OD-0.1 approved; any required OD-0.2 corrections committed.
- **Acceptance criteria:** Roles, task cycle, document hierarchy, and current gate are understood and accepted.
- **Cursor use:** Not required unless a specific repository task is identified.

**Phase 0 exit gate:** Documentation baseline is accepted, and the Product Owner confirms the project is ready to begin Project Intake. This does not authorise application implementation.

## 5. Strategic and discovery work

### Phase 1 — Project Intake

Purpose: turn the broad product idea into a narrow, falsifiable problem definition.

#### OD-1.1 — Review the current problem hypothesis
- **Owner:** ChatGPT + Product Owner
- **Status:** `NOT STARTED`
- **Work:** Challenge the proposed manual order-entry pain; separate personal assumptions from evidence; identify the riskiest assumptions.
- **Deliverable:** Revised problem statement and assumption register.
- **Cursor:** Not required.

#### OD-1.2 — Define candidate customer and user profiles
- **Owner:** ChatGPT + Product Owner
- **Status:** `NOT STARTED`
- **Work:** Compare candidate company profiles and buyer/user roles without prematurely selecting a vertical.
- **Deliverable:** Candidate ICPs and qualification criteria.
- **Cursor:** Optional formatting/research organisation only, with a separate authorised task.

#### OD-1.3 — Map the current workflow and failure points
- **Owner:** ChatGPT + Product Owner
- **Status:** `NOT STARTED`
- **Work:** Map the actual current-state process from receipt to ERP entry, including exceptions and handoffs.
- **Deliverable:** Current-state workflow and problem points.
- **Cursor:** Not required.

#### OD-1.4 — Define a testable first-use-case hypothesis
- **Owner:** ChatGPT + Product Owner
- **Status:** `NOT STARTED`
- **Work:** Form a narrow hypothesis for one workflow and define what must be observed to validate it.
- **Deliverable:** Testable use-case statement and explicit non-goals.
- **Cursor:** Not required.

#### OD-1.5 — Approve Project Intake
- **Owner:** Product Owner
- **Status:** `NOT STARTED`
- **Prerequisites:** OD-1.1 through OD-1.4 reviewed.
- **Deliverable:** Approved Project Intake record.
- **Exit criteria:** Problem, candidate segment, user, workflow, and next validation steps are explicitly accepted.
- **Cursor:** Not authorised to approve.

**Phase 1 exit gate:** Product Owner explicitly approves the Project Intake. Approval permits customer discovery planning, not production implementation.

### Phase 2 — Customer and market discovery

Purpose: determine whether the problem is frequent, costly, reachable, and commercially meaningful.

#### OD-2.1 — Prepare interview guide and evidence log
- **Owner:** ChatGPT + Product Owner
- **Status:** `NOT STARTED`
- **Deliverable:** Interview script, evidence log template, and observation rubric.
- **Cursor:** May format supplied material only under a separate task.

#### OD-2.2 — Build and qualify a prospect list
- **Owner:** Product Owner + ChatGPT
- **Status:** `NOT STARTED`
- **Deliverable:** Qualified prospect list with source and qualification notes.
- **Rule:** Company category alone is not proof of workflow fit.

#### OD-2.3 — Conduct discovery interviews
- **Owner:** Product Owner
- **Status:** `NOT STARTED`
- **Initial activity target:** 10–15 interviews; this is not a success threshold.
- **Deliverable:** Dated notes with interviewee role, observations, and evidence strength.

#### OD-2.4 — Obtain representative sample data with permission
- **Owner:** Product Owner
- **Status:** `BLOCKED`
- **Prerequisites:** Explicit customer permission; agreed anonymisation/minimisation; documented handling and storage approach.
- **Deliverable:** Approved sample set and data-handling record.
- **Prohibited:** Uploading real customer documents to external AI providers without an approved data flow.

#### OD-2.5 — Evaluate problem evidence and commercial signal
- **Owner:** ChatGPT + Product Owner
- **Status:** `NOT STARTED`
- **Deliverable:** Evidence-based ICP/vertical recommendation, quantified baseline where possible, and pilot-path assessment.
- **Exit criteria:** Repeated pain is supported and at least one credible pilot path exists, or the hypothesis is revised/stopped.

**Phase 2 exit gate:** Product Owner decides whether to proceed to feasibility, revise the hypothesis, investigate another opportunity, or stop.

### Phase 3 — Technical feasibility

Purpose: answer specific technical uncertainties with the smallest safe experiment, not build the application prematurely.

#### OD-3.1 — Define feasibility questions and benchmark protocol
- **Owner:** ChatGPT + Product Owner
- **Status:** `BLOCKED`
- **Prerequisites:** Phase 2 evidence identifies a concrete workflow and representative document types.
- **Deliverable:** Experiment plan, metrics, ground-truth method, and pass/revise/stop criteria.

#### OD-3.2 — Prepare approved test corpus and ground truth
- **Owner:** Product Owner; ChatGPT supports
- **Status:** `BLOCKED`
- **Prerequisites:** Customer permission, anonymisation, and approved data flow.
- **Deliverable:** Minimal representative test corpus and manually verified ground truth.

#### OD-3.3 — Benchmark deterministic parsing and extraction
- **Owner:** Cursor, with ChatGPT review
- **Status:** `BLOCKED`
- **Prerequisites:** OD-3.1 and OD-3.2 approved; a narrowly scoped experiment prompt is issued.
- **Scope:** Only the selected sample formats and agreed fields.
- **Deliverable:** Reproducible results, field-level error analysis, and limitations.

#### OD-3.4 — Evaluate OCR/LLM assistance only where justified
- **Owner:** Cursor + ChatGPT; Product Owner approves data flow
- **Status:** `BLOCKED`
- **Prerequisites:** Evidence that deterministic methods are insufficient; approved provider/data flow; explicit experiment authorisation.
- **Deliverable:** Comparative results, cost/latency observations, failure modes, and data-handling notes.

#### OD-3.5 — Assess catalogue matching
- **Owner:** Cursor + ChatGPT
- **Status:** `BLOCKED`
- **Prerequisites:** Approved catalogue sample and ground truth.
- **Deliverable:** Matching benchmark, ambiguity cases, and human-resolution requirements.

#### OD-3.6 — Feasibility decision
- **Owner:** Product Owner + ChatGPT
- **Status:** `BLOCKED`
- **Prerequisites:** Relevant experiments and customer evidence reviewed.
- **Exit criteria:** Explicit proceed/revise/stop decision supported by evidence.

**Phase 3 exit gate:** Technical feasibility is sufficient for a narrow pilot, or the concept is revised/stopped. Passing this gate still does not authorise production application implementation.

### Phase 4 — Product specification and architecture

Purpose: define exactly what will be built for a validated pilot.

#### OD-4.1 — Approve pilot workflow and MVP boundary
- **Owner:** Product Owner + ChatGPT
- **Status:** `BLOCKED`
- **Prerequisites:** Phase 2 discovery and Phase 3 feasibility decisions.
- **Deliverable:** Approved workflow, supported inputs, explicit exclusions, and measurable outcomes.

#### OD-4.2 — Define UX, states, and review/approval behaviour
- **Owner:** ChatGPT + Product Owner
- **Status:** `BLOCKED`
- **Deliverable:** UX flows, order states, validation, correction, approval, and exception behaviour.

#### OD-4.3 — Select architecture and technology
- **Owner:** ChatGPT recommends; Product Owner approves
- **Status:** `BLOCKED`
- **Prerequisites:** Validated workflow, sample formats, deployment/data-protection constraints.
- **Deliverable:** Approved architecture and stack decision record.

#### OD-4.4 — Define data contracts, export, and security requirements
- **Owner:** ChatGPT + Product Owner
- **Status:** `BLOCKED`
- **Deliverable:** Data model, API contracts, CSV schema, retention/deletion, access controls, and external AI data-flow decision.

#### OD-4.5 — Create implementation-ready specifications and test plan
- **Owner:** ChatGPT + Product Owner; Cursor may help with bounded documentation
- **Status:** `BLOCKED`
- **Deliverable:** Approved project spec, architecture, API/data model, UI/UX, security, and testing documents.

#### OD-4.6 — Implementation entry approval
- **Owner:** Product Owner
- **Status:** `BLOCKED`
- **Prerequisites:** OD-4.1 through OD-4.5 accepted.
- **Acceptance criteria:** Product Owner explicitly approves the pilot scope, architecture, data handling, and implementation plan.
- **Cursor:** Cannot approve or self-unblock this task.

**Phase 4 exit gate:** Explicit Product Owner approval of implementation entry. Only then may Phase 5 implementation tasks be moved to `READY`.

## 6. Conditional implementation task map

> All tasks in this section are intentionally `BLOCKED`. Their titles describe a possible sequence, not an approved feature commitment. Split each into smaller Cursor-sized tasks only after Phase 4 approval and only using validated pilot requirements.

### Phase 5 — MVP implementation

| Task group | Candidate work | Initial status |
|---|---|---|
| OD-5.1 | Repository/app foundation and environment configuration | `BLOCKED` |
| OD-5.2 | Core data model and intake lifecycle | `BLOCKED` |
| OD-5.3 | Secure file intake and storage | `BLOCKED` |
| OD-5.4 | Approved document parsing for pilot formats | `BLOCKED` |
| OD-5.5 | Normalized order schema and validation | `BLOCKED` |
| OD-5.6 | Catalogue import and deterministic matching | `BLOCKED` |
| OD-5.7 | Optional AI-assisted extraction/matching for validated cases | `BLOCKED` |
| OD-5.8 | Human review UI and source traceability | `BLOCKED` |
| OD-5.9 | Explicit approval and audit trail | `BLOCKED` |
| OD-5.10 | Customer-agreed CSV export | `BLOCKED` |
| OD-5.11 | Error handling and pilot-level operational visibility | `BLOCKED` |

For each group, a separate task breakdown must define exact files, contracts, acceptance criteria, tests, and exclusions. Do not create all detailed implementation subtasks before the architecture and pilot scope are approved.

**Phase 5 exit gate:** Approved end-to-end acceptance criteria pass using approved test data; limitations are documented.

### Phase 6 — Pilot readiness and hardening

| Task group | Candidate work | Initial status |
|---|---|---|
| OD-6.1 | Authentication and access boundaries | `BLOCKED` |
| OD-6.2 | Secrets and environment hardening | `BLOCKED` |
| OD-6.3 | Retention, deletion, and file access controls | `BLOCKED` |
| OD-6.4 | Recovery, logging, and monitoring | `BLOCKED` |
| OD-6.5 | Backup/restore and operational runbook | `BLOCKED` |
| OD-6.6 | Customer workflow and CSV compatibility verification | `BLOCKED` |
| OD-6.7 | Pilot readiness review and rollback plan | `BLOCKED` |

**Phase 6 exit gate:** Product Owner and customer sponsor approve pilot readiness and data-processing arrangements.

### Phase 7 — Pilot execution and evaluation

| Task group | Candidate work | Initial status |
|---|---|---|
| OD-7.1 | Controlled pilot onboarding | `BLOCKED` |
| OD-7.2 | Baseline and assisted workflow measurement | `BLOCKED` |
| OD-7.3 | Accuracy, review effort, reliability, and cost analysis | `BLOCKED` |
| OD-7.4 | Customer feedback and commercial evaluation | `BLOCKED` |
| OD-7.5 | Continue / revise / expand / stop decision | `BLOCKED` |

**Phase 7 exit gate:** Evidence-based decision recorded. A successful pilot does not automatically authorise expansion to other verticals or workflows.

## 7. Current project snapshot

| Area | Current status |
|---|---|
| Product hypothesis | Draft; unvalidated |
| Proposed MVP | Not approved |
| Target vertical | Open |
| Customer discovery | Not yet completed |
| Customer sample documents | Not yet obtained/approved |
| Technical feasibility | Not tested |
| Architecture | Provisional |
| Application implementation | Not authorised |
| Deployment | Not authorised |
| Current Cursor task | `OD-0.1` — read-only documentation audit |
| Current task status | `READY`, subject to this plan being committed and present in the working branch |

## 8. Change log

- **0.2 — 5 December 2026:** Added operational task workflow, explicit statuses/owners, discovery and implementation gates, one-task-at-a-time rules, and first read-only Cursor task.
