# Order Desk

**AI-assisted B2B order intake and processing workspace.**

Order Desk is a product hypothesis for helping small and midsize B2B distributors transform incoming customer order documents into structured, reviewable order drafts.

The employee remains in control: extracted data is checked, corrected, and explicitly approved before export.

## Project status

**Current stage:** Early product development and validation.

**Application status:** Development plan defined; implementation not yet started.

**Market status:** Customer problem, target vertical, and willingness to pay remain unvalidated.

**Primary market hypothesis:** Germany / DACH.

**Initial workflow hypothesis:** PDF/XLSX order upload → structured extraction → catalogue matching → employee review → approval → CSV export.

## Product principles

- Human approval is required before export.
- Unknown or ambiguous values must remain visible.
- Never invent customers, products, SKUs, quantities, units, prices, or delivery dates.
- The existing ERP remains the authoritative system.
- Start with a narrow workflow and synthetic demonstration data.
- Do not process real customer documents or send them to external AI providers without explicit approval and appropriate safeguards.

## Documentation

| File | Purpose |
|---|---|
| `docs/01_PRODUCT_BRIEF.md` | Product concept and problem hypothesis |
| `docs/02_MVP_SCOPE.md` | Proposed MVP scope and release gates |
| `docs/03_PRIMARY_WORKFLOW.md` | Main user workflow and exception handling |
| `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md` | Target customers and market hypotheses |
| `docs/05_TECHNICAL_DIRECTION.md` | Provisional technical direction |
| `docs/06_VALIDATION_PLAN.md` | Customer discovery and validation |
| `docs/07_OPEN_DECISIONS.md` | Unresolved decisions and risks |
| `docs/08_GLOSSARY.md` | Project terminology |
| `docs/09_AI_INSTRUCTIONS.md` | Operating rules for ChatGPT and Cursor |
| `docs/10_DEVELOPMENT_PLAN.md` | Strategic product roadmap |
| `docs/11_CURSOR_TASK_PLAN.md` | Discovery, decisions, and approval gates |
| `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` | Main technical implementation plan with phases and subphases |

## Development workflow

The primary application development plan is:

`docs/12_APPLICATION_DEVELOPMENT_PLAN.md`

It defines the implementation sequence from the technical baseline through the application foundation, UI, order management, document processing, catalogue matching, review, approval, CSV export, and pilot readiness.

Work is performed one subphase at a time:

1. Select the next eligible subphase from the application development plan.
2. Define its exact scope and acceptance criteria.
3. Give Cursor one focused implementation task.
4. Review the resulting changes.
5. Accept or request corrections.
6. Commit and push accepted work.
7. Update the progress state before starting the next subphase.

A checkbox marked complete by Cursor means implementation has been submitted for review. It is not final approval until reviewed.

## Current development priorities

1. Confirm the initial technical baseline.
2. Build the application foundation.
3. Create the first usable order-management interface.
4. Implement the document-to-order workflow.
5. Add catalogue matching, validation, and human approval.
6. Implement the agreed CSV export.
7. Prepare for a controlled pilot only after the necessary validation and data-protection gates.

## Scope boundaries

The first MVP is not intended to be a full ERP, CRM, WMS, procurement platform, or autonomous order-processing agent.

Direct ERP posting, automatic inbox monitoring, multi-tenant SaaS infrastructure, and broad integrations are outside the initial MVP unless customer evidence justifies a change.

## Roles

- **Product Owner:** makes product decisions, approves scope, and controls commits and releases.
- **ChatGPT:** Product Analyst, Technical Lead, planning partner, and code reviewer.
- **Cursor:** task-scoped implementation assistant. It executes only the explicitly authorised subphase.

See `docs/09_AI_INSTRUCTIONS.md` for the complete working rules.