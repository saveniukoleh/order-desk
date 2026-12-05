
# Order Desk — Project Documentation

**Status:** Discovery / pre-MVP  
**Version:** 0.2  
**Date:** 5 December 2026

Order Desk is an early-stage product hypothesis: an AI-assisted order-intake tool for B2B distributors. The current concept is to turn incoming customer order information into structured, reviewable order drafts, support catalogue matching, require employee approval, and export approved data for the customer's existing order-entry workflow.

This repository currently contains project documentation only. It does not yet contain an application implementation.

## Documentation

### Product and discovery
- [`docs/01_PRODUCT_BRIEF.md`](docs/01_PRODUCT_BRIEF.md)
- [`docs/02_MVP_SCOPE.md`](docs/02_MVP_SCOPE.md)
- [`docs/03_PRIMARY_WORKFLOW.md`](docs/03_PRIMARY_WORKFLOW.md)
- [`docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md`](docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md)
- [`docs/06_VALIDATION_PLAN.md`](docs/06_VALIDATION_PLAN.md)
- [`docs/07_OPEN_DECISIONS.md`](docs/07_OPEN_DECISIONS.md)
- [`docs/08_GLOSSARY.md`](docs/08_GLOSSARY.md)

### Engineering and project execution
- [`docs/05_TECHNICAL_DIRECTION.md`](docs/05_TECHNICAL_DIRECTION.md) — provisional direction, not an approved architecture.
- [`docs/09_AI_INSTRUCTIONS.md`](docs/09_AI_INSTRUCTIONS.md) — mandatory rules for AI-assisted work.
- [`docs/10_DEVELOPMENT_PLAN.md`](docs/10_DEVELOPMENT_PLAN.md) — strategic, gated project roadmap.
- [`docs/11_CURSOR_TASK_PLAN.md`](docs/11_CURSOR_TASK_PLAN.md) — operational task tracker and phase/subphase status.

## Which plan is authoritative?

The two plans have different purposes:

- `10_DEVELOPMENT_PLAN.md` explains **why and in what order** the project moves through discovery, feasibility, specification, implementation, and pilot evaluation. It defines strategic gates.
- `11_CURSOR_TASK_PLAN.md` defines **the currently authorised task**, its owner, status, scope, acceptance criteria, and prerequisites. It is the operational source of truth for task execution.

If the documents appear to conflict, stop and ask the Product Owner. Do not infer permission from a future phase appearing in either plan.

## Current status

The product hypothesis and proposed MVP are not validated or approved for implementation. The immediate authorised work is limited to repository/documentation baseline verification and Project Intake preparation.

**Application implementation is not authorised.** No production code, customer-data processing, external AI document processing, mailbox/ERP integration, or deployment may begin until the relevant gates are explicitly approved.

## Core product principle

AI may prepare and suggest order data. A human employee must review and explicitly approve an order before export. Order Desk must not silently guess uncertain values or autonomously post orders into an ERP.
