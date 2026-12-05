# 7. Open Decisions and Risks

These decisions are intentionally unresolved. They should be answered with evidence, not guessed during implementation.

| ID | Decision / unknown | Why it matters | How to resolve |
|---|---|---|---|
| D-01 | Which vertical is the first beachhead? | Determines document patterns, catalogue structure, and sales messaging. | Compare interviews and sample orders across 2–3 verticals. |
| D-02 | Which document types are essential? | Defines extraction complexity. | Inspect anonymised real orders. |
| D-03 | Is email inbox connection needed in the pilot? | Changes security, permissions, and integration scope. | Start with upload; validate whether upload is acceptable. |
| D-04 | What is the first customer's ERP? | Determines export schema and future integration path. | Ask during discovery; do not assume SAP. |
| D-05 | Which fields are mandatory? | Defines validation and approval rules. | Review real order-entry process and sample exports. |
| D-06 | How should customer-specific SKUs be mapped? | May be the hardest reusable product problem. | Obtain catalogue and mapping examples. |
| D-07 | Which extraction approach is accurate enough? | Drives cost, latency, and reliability. | Benchmark parsing/OCR/LLM options on sample documents. |
| D-08 | What hosting and data-processing setup is acceptable? | Required before processing real customer data. | Confirm customer requirements and legal obligations. |
| D-09 | What measurable outcome justifies payment? | Determines ROI and pricing. | Establish baseline and pilot metrics with a buyer. |
| D-10 | Is the working name “Order Desk” usable? | Branding and domain may conflict with existing products. | Perform name/domain/trademark checks before public launch. |

## Key risks

- **False-positive extraction:** a plausible but incorrect value can create a costly order error.
- **SKU ambiguity:** customer-specific descriptions may not map cleanly to a catalogue.
- **Document variability:** a narrow MVP can become a custom-services project if scope is not controlled.
- **ERP friction:** CSV import may be less standardised than expected.
- **Data protection:** customer orders can contain personal and commercially sensitive data.
- **Weak willingness to pay:** time savings may be real but not large enough to support a standalone product.
- **Founder bandwidth:** avoid building integrations and SaaS infrastructure before a paid pilot.

## Decision log

Record each material decision with date, decision, evidence, alternatives considered, and consequences. Do not silently turn assumptions into requirements.
