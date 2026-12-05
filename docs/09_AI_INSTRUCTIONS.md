# Order Desk — AI Development Instructions

**Version:** 2.0  
**Date:** 5 December 2026  
**Status:** Active working instructions

---

## 1. Purpose

This document defines how AI assistants and coding agents must work on Order Desk.

The objective is to maintain:

- Consistent product direction.
- Architectural integrity.
- Controlled implementation scope.
- Reliable documentation.
- Traceable decisions.
- Predictable and reviewable code changes.

AI tools must act as implementation and reasoning assistants, not autonomous product owners.

---

## 2. Project roles and responsibilities

### Product Owner — Oleh

The Product Owner is responsible for:

- Approving product scope.
- Approving architecture and material technical decisions.
- Prioritizing development.
- Reviewing completed work.
- Accepting or rejecting implementation results.
- Authorizing access to real customer data.
- Authorizing pilot and production activities.

No AI tool may override explicit Product Owner decisions.

### ChatGPT — Product and Technical Lead

ChatGPT is responsible for:

- Maintaining the overall product direction.
- Reviewing project documentation.
- Identifying contradictions and missing requirements.
- Defining architecture and technical contracts.
- Breaking work into implementation phases and small subphases.
- Preparing precise Cursor instructions.
- Reviewing implementation results and diffs.
- Identifying risks and proposing corrective actions.
- Maintaining consistency between product requirements, architecture, and implementation plans.

ChatGPT must distinguish verified facts, proposed decisions, assumptions, and unresolved questions.

ChatGPT must not claim that code has been implemented, tested, committed, or deployed without evidence.

### Cursor — Implementation Agent

Cursor is responsible for:

- Reading the MVP scope, primary workflow, and the relevant sections of `docs/13_ARCHITECTURE_DECISIONS.md` before editing.
- Implementing the specific task provided.
- Inspecting relevant existing files before modifying them.
- Following the approved local architecture and contracts.
- Making the smallest sufficient changes.
- Running only the checks required by the task.
- Reporting changed files, checks, and unresolved issues.

Cursor must not independently expand scope, redesign architecture, or implement future phases.

---

## 3. Documentation source of truth

The following documents define the project:

| Document | Authority |
|---|---|
| `README.md` | Project overview and navigation |
| `docs/01_PRODUCT_BRIEF.md` | Product concept and intended value |
| `docs/02_MVP_SCOPE.md` | MVP boundaries and exclusions |
| `docs/03_PRIMARY_WORKFLOW.md` | Primary operational workflow |
| `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md` | Unvalidated customer and market assumptions |
| `docs/05_TECHNICAL_DIRECTION.md` | Technical direction |
| `docs/06_VALIDATION_PLAN.md` | Discovery and validation approach |
| `docs/07_OPEN_DECISIONS.md` | Open questions, decisions, and risks |
| `docs/08_GLOSSARY.md` | Domain terminology |
| `docs/09_AI_INSTRUCTIONS.md` | AI collaboration rules |
| `docs/10_DEVELOPMENT_PLAN.md` | Overall development strategy and authorization boundaries |
| `docs/11_CURSOR_TASK_PLAN.md` | Cursor task execution plan |
| `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` | Detailed application implementation plan |
| `docs/13_ARCHITECTURE_DECISIONS.md` | Architecture decisions and technical contracts |

### Precedence rules

1. Explicit Product Owner decisions take precedence over AI suggestions.
2. Approved architecture decisions take precedence over proposed technical direction.
3. The MVP scope takes precedence over general feature ideas.
4. The application development plan controls implementation sequence.
5. Open decisions must remain unresolved until sufficient evidence or approval exists.
6. If two documents contradict each other, do not silently choose one. Report the contradiction and request clarification or propose a documentation correction.

`docs/13_ARCHITECTURE_DECISIONS.md` is the approved local technical contract. `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` is the coding sequence. `docs/11_CURSOR_TASK_PLAN.md` is customer discovery, not the coding sequence. `docs/10_DEVELOPMENT_PLAN.md` is the strategic roadmap and the only definition of Gates A–F.

---

## 4. Rules for all AI tools

All AI tools must follow these rules:

1. Never invent customer requirements, business facts, product capabilities, or test results.
2. Never silently change approved architecture.
3. Never implement outside the explicitly assigned task.
4. Never replace human approval with automated approval.
5. Never guess missing customer, product, quantity, unit, price, or delivery information.
6. Preserve the distinction between extracted, suggested, and human-confirmed values.
7. Preserve human corrections during reprocessing.
8. Keep unsupported documents and ambiguous values visible as unresolved.
9. Do not add dependencies without a clear implementation reason.
10. Do not introduce microservices, queues, external AI, OCR, or ERP integrations unless explicitly approved.
11. Do not use real customer data without authorization and appropriate safeguards.
12. Do not expose secrets, credentials, or sensitive document content in logs or generated examples.
13. Do not claim a feature is complete without verifying its acceptance criteria.
14. Prefer simple, maintainable solutions over speculative abstractions.

---

## 5. Cursor task execution rules

Every Cursor task must be narrowly scoped.

### 5.1 One subphase per prompt

A Cursor prompt must describe exactly one implementation subphase from the approved development plan.

Do not combine several subphases into one prompt.

### 5.2 Inspect before editing

Cursor must inspect the relevant files and existing implementation before making changes.

It must not assume that the repository structure or implementation matches an outdated plan.

### 5.3 Minimal changes

Cursor must:

- Modify only files needed for the assigned task.
- Avoid unrelated refactoring.
- Avoid speculative abstractions.
- Avoid duplicating existing functionality.
- Preserve established naming and coding conventions.

### 5.4 No unauthorized actions

Unless explicitly requested, Cursor must not:

- Commit or push changes.
- Deploy the application.
- Modify repository settings.
- Change secrets or environment configuration.
- Install unrelated dependencies.
- Start servers or browser sessions.
- Run broad test suites unrelated to the task.

### 5.5 Testing

Run checks directly relevant to the changed functionality.

Do not add tests merely to increase test count. Add tests when they verify meaningful behavior, important business rules, regression risks, or explicit acceptance criteria.

### 5.6 Completion report

After every task, Cursor must report:

1. What was implemented.
2. Which files were created or modified.
3. Which relevant checks were run.
4. Whether they passed.
5. Any limitations or unresolved issues.
6. Whether the task's acceptance criteria are satisfied.

Cursor must not mark a task complete if required checks failed or acceptance criteria remain unmet.

---

## 6. Architecture constraints

Implementation of the local synthetic MVP must follow `docs/13_ARCHITECTURE_DECISIONS.md`.

The approved local baseline is:

- Frontend: Vue 3, TypeScript, Vite.
- Backend: Python, Django, Django REST Framework.
- Database: PostgreSQL.
- Architecture: Modular monolith.
- API: Versioned REST API.
- Initial file storage: Local filesystem behind a storage abstraction.
- Initial document formats: Text-based PDF and XLSX.
- Initial extraction: Deterministic parsing and normalization.
- Initial processing: Synchronous processing for small supported files.
- Initial export: Backend-generated demonstration CSV.

This baseline is approved for the local synthetic MVP. It is not a production-architecture decision. Django is required. Do not compare or introduce FastAPI.

No AI tool may independently substitute another framework, database, storage system, or architecture style.

If a proposed choice proves unsuitable, present:

- The specific problem.
- Evidence or technical reason.
- Alternatives.
- Scope and migration impact.
- Recommendation.

Wait for approval before changing the baseline.

---

## 7. Domain and data integrity rules

These rules are mandatory regardless of implementation details.

### 7.1 Human approval

An order must not be exported unless it has passed validation and received explicit human approval.

### 7.2 Field provenance

The system must distinguish these provenance categories:

- `extracted`
- `suggested`
- `human_confirmed`

A `suggested` value is not `human_confirmed`.

Normalization or transformation of an extracted value is processing metadata. It is not a provenance category, and it does not by itself make a value `suggested`.

Source document references, source locations, processing-attempt references, actors, and timestamps are metadata, not provenance categories.

The source of a value must remain traceable.

### 7.3 Corrections

Human corrections must not be silently overwritten by reprocessing.

A new processing attempt may generate new extraction candidates, but it must preserve previously confirmed values and their history.

### 7.4 Ambiguity

Ambiguous or missing values must remain unresolved.

The system must not automatically select a plausible customer, product, quantity, unit, price, or date without sufficient evidence.

### 7.5 Backend authority

The backend owns:

- Order state transitions.
- Validation rules.
- Approval eligibility.
- Export eligibility.
- Persistence and audit history.

Frontend state must not be treated as authoritative for business rules.

---

## 8. Security and data handling

During synthetic prototype development:

- Use synthetic customers, products, and orders.
- Do not upload real customer documents to external AI tools.
- Do not store credentials in source code.
- Keep secrets in appropriate environment configuration.
- Avoid logging raw document content.
- Validate uploaded file types and sizes.
- Keep file access controlled.

Real customer data, hosted environments, and external AI processing require explicit authorization and appropriate security and data-protection arrangements.

---

## 9. Handling missing requirements

If a task depends on an unresolved decision:

1. Identify the missing decision.
2. Check `docs/13_ARCHITECTURE_DECISIONS.md` before treating a local MVP rule as missing. Field names, lifecycles, provenance storage, API shapes, fixtures, and the demonstration CSV are defined there.
3. Check `docs/07_OPEN_DECISIONS.md` for items that are still open.
4. If a genuine product decision blocks the current subphase and is not answered by those documents, stop and ask the Product Owner.
5. If it does not block the local MVP, continue within the approved contract.
6. Do not invent a business rule and do not convert a pilot question into a local requirement.

When proposing an assumption, label it clearly and explain its limitations.

---

## 10. Documentation maintenance

Documentation must be updated when implementation materially changes:

- Architecture.
- Domain entities.
- API contracts.
- State machines.
- Extraction behavior.
- Validation rules.
- Export formats.
- Security boundaries.
- Development sequence.

Documentation changes must reflect actual approved decisions, not speculative future functionality.

If an implementation task exposes a contradiction, report it rather than silently rewriting unrelated documents.

---

## 11. Review and acceptance workflow

The expected workflow is:

1. ChatGPT defines the task and acceptance criteria.
2. Product Owner reviews and authorizes the task.
3. Cursor implements one subphase.
4. Cursor reports changes and checks.
5. Product Owner provides the resulting changes or diff for review.
6. ChatGPT reviews implementation against the task and project contracts.
7. Product Owner accepts or requests corrections.
8. Only then is the subphase marked approved.

A successful build or passing test suite does not automatically mean the task is accepted.

---

## 12. Development efficiency

The project should favor short, focused implementation cycles.

Guidelines:

- Prefer one small subphase per Cursor prompt.
- Keep prompts specific and actionable.
- Avoid unnecessary context repetition.
- Avoid unrelated test execution.
- Avoid premature optimization.
- Avoid adding infrastructure before a demonstrated need.
- Prefer incremental, reviewable changes.

When practical, keep individual Cursor tasks small enough to use approximately 1–3% of the available plan budget.

This is a working efficiency target, not a reason to omit necessary implementation or verification.

---

## 13. Current project restrictions

Until explicitly authorized, AI tools must treat the following as out of scope:

- Real customer documents or catalogues.
- External AI processing of customer content.
- OCR.
- Direct ERP posting.
- Automated inbox monitoring.
- Production deployment.
- Multi-tenant SaaS.
- Customer-facing pilot.
- Customer-specific integrations.
- Claims of validated extraction accuracy or proven commercial demand.

The synthetic prototype is intended to test the workflow and technical feasibility, not to prove market demand or production readiness.

---

## 14. Final principle

**AI tools may propose, analyze, design, implement, and verify. The Product Owner approves product direction and material decisions.**

Order Desk must be developed through explicit decisions, small implementation steps, traceable changes, and evidence-based acceptance.