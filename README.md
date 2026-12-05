# Order Desk

**AI-assisted B2B order intake and processing workspace.**

Order Desk is an early-stage product hypothesis focused on helping small and midsize B2B distributors transform incoming customer order documents into structured, reviewable order drafts.

The employee remains in control: extracted information is reviewed, corrected, validated, and explicitly approved before export.

The initial target market hypothesis is Germany / DACH.

## Project status

**Current stage:** Product definition, technical planning, and validation preparation.

**Application status:** Documentation and development plans are defined. Application code has not yet been started.

**Architecture status:** Proposed baseline documented; awaiting explicit Product Owner approval.

**Market status:** Target vertical, customer problem, willingness to pay, and expected ROI remain unvalidated.

**Prototype authorization:** Synthetic-data development is authorized. Real customer data, external AI processing of customer documents, customer-facing deployment, and production use are not authorized.

**Initial workflow hypothesis:**

PDF/XLSX upload → structured extraction → catalogue matching → employee review → validation → human approval → CSV export.

## Product principles

- Human approval is mandatory before export.
- Unknown and ambiguous values must remain visible and unresolved.
- Never invent customers, products, SKUs, quantities, units, prices, or delivery dates.
- Extracted, suggested, and human-confirmed values must remain distinguishable.
- Reprocessing must not silently overwrite human corrections.
- The existing ERP remains the authoritative system.
- Start with a narrow workflow and synthetic demonstration data.
- Real customer documents must not be processed without explicit authorization and appropriate safeguards.

## Documentation

| File | Purpose |
|---|---|
| `docs/01_PRODUCT_BRIEF.md` | Product concept and problem hypothesis |
| `docs/02_MVP_SCOPE.md` | MVP scope, boundaries, and release gates |
| `docs/03_PRIMARY_WORKFLOW.md` | Main user workflow and exception handling |
| `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md` | Target customers and market hypotheses |
| `docs/05_TECHNICAL_DIRECTION.md` | Proposed technical direction |
| `docs/06_VALIDATION_PLAN.md` | Customer discovery and validation |
| `docs/07_OPEN_DECISIONS.md` | Open decisions, implementation contracts, and risks |
| `docs/08_GLOSSARY.md` | Project terminology |
| `docs/09_AI_INSTRUCTIONS.md` | Operating rules for ChatGPT and Cursor |
| `docs/10_DEVELOPMENT_PLAN.md` | Strategic development plan and authorization boundaries |
| `docs/11_CURSOR_TASK_PLAN.md` | Cursor task execution plan |
| `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` | Detailed application implementation plan and phases |
| `docs/13_ARCHITECTURE_DECISIONS.md` | Proposed application architecture and technical decisions |

## Proposed technical baseline

The current architecture proposal is documented in `docs/13_ARCHITECTURE_DECISIONS.md`.

The proposed stack is:

- **Frontend:** Vue 3, TypeScript, Vite.
- **Backend:** Python, Django, Django REST Framework.
- **Database:** PostgreSQL.
- **Architecture:** Modular monolith.
- **API:** Versioned REST API.
- **Initial storage:** Local filesystem behind a storage abstraction.
- **Initial document processing:** Deterministic PDF and XLSX parsing.
- **Initial export:** Backend-generated demonstration CSV.

These choices remain proposals until explicitly approved by the Product Owner.

## Development workflow

The primary implementation plan is:

`docs/12_APPLICATION_DEVELOPMENT_PLAN.md`

The architecture baseline must first be reconciled and approved through Phase 0.

Implementation then proceeds incrementally:

1. Select the next eligible subphase.
2. Define its exact scope and acceptance criteria.
3. Prepare one focused Cursor task.
4. Implement only the assigned subphase.
5. Review the resulting changes and relevant checks.
6. Accept the work or request corrections.
7. Commit and push accepted changes.
8. Update development progress.

Cursor must not independently expand scope or change approved architecture.

A task marked complete by Cursor is submitted for review, not automatically accepted.

See `docs/09_AI_INSTRUCTIONS.md` for the full collaboration and implementation rules.

## Current development priorities

1. Finalize and approve the architecture baseline.
2. Define the initial domain model and order/document state machines.
3. Define field provenance, API contracts, and synthetic document fixtures.
4. Agree on the demonstration CSV contract.
5. Start the application foundation.
6. Build the first usable order-management workflow.
7. Implement deterministic document extraction and catalogue matching.
8. Add validation, human approval, and CSV export.
9. Evaluate technical prototype results.
10. Prepare customer discovery and pilot requirements separately.

## Scope boundaries

The initial MVP is not intended to be a full ERP, CRM, WMS, procurement platform, or autonomous order-processing agent.

The following are outside the initial implementation scope unless explicitly approved:

- Direct ERP posting.
- Automatic inbox monitoring.
- OCR and broad document-layout coverage.
- External AI processing of customer documents.
- Multi-tenant SaaS infrastructure.
- Customer-specific integrations.
- Production deployment.

## Roles

- **Product Owner:** Owns product direction, approves scope and architecture, and controls acceptance, commits, and releases.
- **ChatGPT:** Product and Technical Lead, responsible for planning, architecture guidance, documentation consistency, and implementation review.
- **Cursor:** Task-scoped implementation agent, responsible for executing explicitly authorized subphases.

## Important distinction

The synthetic prototype is intended to test the workflow and technical feasibility.

It does not establish:

- Validated customer demand.
- Proven extraction accuracy on real documents.
- Demonstrated commercial ROI.
- Production readiness.
- Authorization to process real customer data.

These require separate evidence and approval.