# Order Desk — Project Documentation

**Status:** Discovery / pre-MVP  
**Version:** 0.1  
**Date:** 5 December 2026

Order Desk is an early-stage product hypothesis: an AI-assisted order-intake tool for B2B distributors. The initial concept is to convert incoming customer order documents into structured order drafts, support catalogue matching, require employee review and approval, and export approved data for the existing ERP workflow.

This repository currently contains project documentation. It does not yet contain an application implementation.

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
- [`docs/09_AI_INSTRUCTIONS.md`](docs/09_AI_INSTRUCTIONS.md) — rules for AI-assisted work.
- [`docs/10_DEVELOPMENT_PLAN.md`](docs/10_DEVELOPMENT_PLAN.md) — gated project roadmap.

## Current status

The product hypothesis and MVP scope are not yet validated or approved for implementation. The next milestone is Project Intake, followed by customer discovery and a technical feasibility experiment.

**Do not begin application implementation until the Project Intake, MVP boundary, and implementation entry criteria are explicitly approved.**

## Core product principle

AI may prepare and suggest order data. A human employee must review and approve an order before it is exported. Order Desk must not silently guess uncertain values or autonomously post orders into an ERP.
