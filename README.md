# Order Desk — Project Documentation

**Status:** Discovery / pre-MVP  
**Version:** 0.1  
**Date:** 5 December 2026

This repository contains the initial product definition for Order Desk. It is a working hypothesis, not a frozen specification. The first objective is to validate a narrow, painful workflow with real German B2B distributors before committing to a production architecture or broad feature set.

## Current product hypothesis

Order Desk helps small and midsize B2B distributors process incoming customer orders that arrive through email attachments and other semi-structured documents. It extracts order data, matches products against a customer/product catalogue, highlights uncertainty, lets an employee review and approve the result, and exports clean order data for the existing ERP workflow.

**Core principle:** AI prepares the order; a human approves it. The initial product must not autonomously submit orders into an ERP.

## Documents

1. `01_PRODUCT_BRIEF.md` — problem, target customer, value proposition.
2. `02_MVP_SCOPE.md` — proposed first release and explicit exclusions.
3. `03_PRIMARY_WORKFLOW.md` — end-to-end user workflow.
4. `04_CUSTOMER_AND_MARKET_HYPOTHESES.md` — ICP, pains, buying roles, evidence quality.
5. `05_TECHNICAL_DIRECTION.md` — provisional architecture and implementation principles.
6. `06_VALIDATION_PLAN.md` — customer discovery and pilot validation.
7. `07_OPEN_DECISIONS.md` — decisions that must be resolved before implementation.
8. `08_GLOSSARY.md` — shared terminology.

## Working rules

- Treat all unverified product and market statements as hypotheses.
- Prefer real customer documents and observed workflows over assumptions.
- Start with one customer segment, one intake workflow, and one export format.
- Keep a human approval step for every order.
- Do not build ERP integrations until a pilot proves the workflow and the first target integration is known.
- Do not add features merely because they are technically interesting.
- Update these documents when a decision is made; record important decisions explicitly.

## Immediate next milestone

Complete discovery: identify 10–15 relevant German distributors, interview operational staff, obtain anonymised sample orders, and confirm whether manual order entry is frequent and costly enough to justify a paid pilot.
