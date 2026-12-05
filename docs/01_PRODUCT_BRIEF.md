# 1. Product Brief

## 1.1 Working name

**Order Desk** — working product name; naming and domain availability are not validated.

## 1.2 Product in one sentence

Order Desk converts incoming B2B customer order documents into structured, reviewable order drafts, reducing manual re-entry while keeping the employee in control.

The local MVP that can be built now uses deterministic parsing of two synthetic layouts. It does not use external AI or OCR. Its behaviour is specified in `docs/02_MVP_SCOPE.md` and `docs/13_ARCHITECTURE_DECISIONS.md`.

## 1.3 Problem hypothesis

Small and midsize wholesalers and distributors may receive customer orders through a mix of:
- email body text;
- PDF order forms;
- Excel spreadsheets;
- scanned documents or attachments;
- customer-specific templates and naming conventions.

An employee may need to open each message and attachment, identify the customer, interpret product descriptions or customer-specific SKUs, check quantities and delivery details, then manually re-enter the order into an ERP or internal system.

Potential consequences:
- time spent on repetitive data entry;
- transcription and SKU-matching errors;
- delayed order confirmation;
- interruptions and workload peaks;
- dependence on experienced employees who know customer-specific product naming.

These are **problem hypotheses**. Their frequency, cost, and severity must be confirmed with target customers.

## 1.4 Target customer hypothesis

Initial geography: Germany / DACH, with Germany as the primary market.

Initial customer profile:
- small or midsize B2B wholesaler / distributor;
- receives recurring orders by email and attachments;
- processes orders manually before entering them into an ERP;
- has a sufficiently stable product catalogue and customer list;
- can provide anonymised historical order examples for a pilot.

Potential verticals to investigate first:
- building materials;
- electrical and industrial supplies;
- wholesale / retail supplies.

Do not target every distributor category simultaneously. Select the first vertical based on interview evidence and access to sample documents.

## 1.5 Users and buyer

**Daily user:** order-entry, inside-sales, customer-service, or sales-operations employee.

**Economic buyer / sponsor:** operations manager, head of order processing, or managing director.

**Possible blocker:** IT / ERP administrator, data-protection owner, or a team member concerned about automation accuracy.

## 1.6 Value proposition hypothesis

“Spend less time transferring customer orders from emails and attachments into your existing order process, without giving up human control.”

Potential measurable outcomes:
- minutes of manual handling saved per order;
- share of orders correctly extracted without manual field correction;
- share of line items matched to the correct catalogue item;
- reduction in order-entry errors;
- time from receipt to a review-ready order.

No numerical ROI claim should be used until measured with real customer data.

## 1.7 Product principles

1. **Human-in-the-loop:** every order is reviewed and approved by an employee.
2. **Evidence and traceability:** show the source document and where extracted values came from where practical.
3. **Uncertainty is visible:** never silently guess a customer, SKU, quantity, unit, price, or delivery date.
4. **Existing systems remain authoritative:** Order Desk prepares structured data; it does not replace the ERP.
5. **Narrow before broad:** one vertical, one workflow, one export path for the first pilot.
6. **Data minimisation:** process only information needed for order intake; define retention and access controls before handling customer data.

## 1.8 Positioning boundaries

Order Desk is initially an order-intake assistant, not:
- a full ERP;
- a CRM;
- a warehouse management system;
- a procurement or supplier-order automation platform;
- an autonomous sales agent;
- a general-purpose document management system.
