# 5. Provisional Technical Direction

**Important:** this is a direction for evaluation, not a final architecture or permission to start implementation.

## 5.1 Constraints and working preferences

- The product should be feasible for a solo technical founder to build and maintain.
- Prefer a small, understandable system over premature enterprise architecture.
- Keep AI usage targeted; deterministic validation and matching should handle predictable rules.
- Keep the first pilot narrow and measurable.
- The founder has practical experience with Vue / TypeScript and Python / Django / PostgreSQL.

## 5.2 Candidate stack

Provisional candidate:
- Frontend: Vue 3 + TypeScript.
- Backend: Python with FastAPI (Django remains an alternative if admin/data workflows make it more suitable).
- Database: PostgreSQL.
- File storage: S3-compatible object storage.
- Background processing: start with the simplest reliable mechanism; add Redis + Celery/RQ only if asynchronous workloads require it.
- Document extraction: evaluate native PDF/text/table extraction and spreadsheet parsing before adding an LLM.
- AI: use an LLM for difficult extraction or mapping cases only; validate output against strict schemas and business rules.

No framework or hosting choice is final until document samples, deployment constraints, and data-protection requirements are understood.

## 5.3 Architecture principles

1. Separate document ingestion, extraction, normalization, matching, validation, review, and export.
2. Store the original file and a normalized representation of extracted data.
3. Use strict schemas for order headers and line items.
4. Treat model output as untrusted input; validate all fields.
5. Keep product matching explainable and reviewable.
6. Preserve source values and human corrections.
7. Make processing idempotent where possible.
8. Log failures without leaking sensitive document contents into general logs.
9. Keep secrets server-side.
10. Design data deletion and retention before processing real customer data.

## 5.4 Data protection and security questions

Before a live pilot, determine:
- whether the company is controller and Order Desk is processor, or another arrangement applies;
- lawful basis and purpose for processing;
- data-processing agreement requirements;
- hosting region and subprocessors;
- retention and deletion policy;
- access control and encryption requirements;
- whether documents contain personal data or commercially sensitive information;
- whether any external AI provider receives document content and under what terms.

Do not upload real customer documents to third-party services until the customer has approved the data flow and the required safeguards are in place.

## 5.5 Integration strategy

First pilot: customer-agreed CSV export, not direct ERP integration.

After validation, select an integration based on:
- actual ERP installed at the first customer;
- documented import API or supported file format;
- implementation effort and ongoing maintenance;
- customer willingness to pay for the integration.

Do not assume SAP is the first integration target.
