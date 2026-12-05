# Order Desk — Application Development Plan

**Version:** 1.0  
**Status:** Working implementation plan  
**Product stage:** Prototype → MVP → Pilot

## Purpose

This is the primary step-by-step application development plan.

Every phase contains small, independently executable Cursor subphases. Complete one subphase at a time, review the diff, and commit the accepted result before moving forward.

The plan describes the intended technical sequence. It does not override customer-data, security, or pilot approval gates in the project documentation.

## Working rules

- One Cursor subphase per task.
- Cursor must not implement future subphases.
- Each subphase should be small enough to target approximately 1–3% Cursor plan usage where practical.
- Cursor reports changed files, implementation details, checks performed, and remaining issues.
- Cursor marks the current subphase `[x]` when implementation is complete, but this means **implemented and awaiting review**, not approved.
- After review, an unsuccessful subphase is returned to `[ ]`; an accepted subphase remains `[x]`.
- The Product Owner commits and pushes accepted work.
- Do not use real customer documents or external AI services without explicit approval.
- Use synthetic demonstration data during initial prototype development.
- Do not add features that are not described in the current subphase.

## Product target

Order Desk is a web application that helps a B2B distributor convert incoming customer orders into structured order drafts.

Target workflow:

1. Upload a PDF or XLSX order document.
2. Create an order intake record.
3. Extract order header and line-item data.
4. Match products against a catalogue.
5. Identify missing, uncertain, or conflicting values.
6. Allow an employee to inspect and correct the order.
7. Require explicit employee approval.
8. Export the approved order as a customer-agreed CSV file.

The ERP remains the authoritative system. Direct ERP integration is outside the first MVP.

---

# Phase 0 — Project baseline and technical decisions

**Goal:** Prepare the repository and agree on the initial implementation foundation.

- [ ] 0.1 — Review repository structure and current documentation
- [ ] 0.2 — Confirm frontend framework and project tooling
- [ ] 0.3 — Confirm backend framework and API approach
- [ ] 0.4 — Confirm initial database and file-storage approach
- [ ] 0.5 — Define prototype environment and synthetic demo data
- [ ] 0.6 — Approve the initial technical foundation

**Deliverable:** Approved technical baseline.

**Exit criteria:** The implementation stack and initial development approach are documented. No customer data is involved.

# Phase 1 — Application foundation

**Goal:** Create the actual application repository structure and make the application runnable.

- [ ] 1.1 — Initialize frontend application with Vue 3 and TypeScript
- [ ] 1.2 — Configure Vite, linting, formatting, and type checking
- [ ] 1.3 — Configure application routing
- [ ] 1.4 — Create the initial application folder structure
- [ ] 1.5 — Configure environment variables and development settings
- [ ] 1.6 — Create the initial application entry point
- [ ] 1.7 — Verify the application build

**Deliverable:** Running frontend application foundation.

# Phase 2 — UI foundation and application layout

**Goal:** Create the visual foundation of Order Desk.

- [ ] 2.1 — Define design tokens and typography
- [ ] 2.2 — Create the main application layout
- [ ] 2.3 — Build sidebar navigation
- [ ] 2.4 — Build the application header
- [ ] 2.5 — Create reusable buttons, inputs, badges, and cards
- [ ] 2.6 — Define responsive layout behaviour
- [ ] 2.7 — Create empty, loading, and error states

**Deliverable:** Consistent application interface and navigation.

# Phase 3 — Dashboard and order management UI

**Goal:** Make the application look and behave like an order-processing workspace.

- [ ] 3.1 — Create dashboard page
- [ ] 3.2 — Define order status model and status labels
- [ ] 3.3 — Create orders overview page
- [ ] 3.4 — Build orders table
- [ ] 3.5 — Add search and status filtering
- [ ] 3.6 — Add sorting and pagination where needed
- [ ] 3.7 — Create synthetic order fixtures
- [ ] 3.8 — Connect the interface to local demonstration data

**Deliverable:** Interactive dashboard and orders list using synthetic data.

# Phase 4 — Order details and review interface

**Goal:** Build the central employee workflow before implementing document extraction.

- [ ] 4.1 — Create order details page
- [ ] 4.2 — Build order header information section
- [ ] 4.3 — Build line-items table
- [ ] 4.4 — Create editable order fields
- [ ] 4.5 — Add missing-field and warning indicators
- [ ] 4.6 — Build source-document preview placeholder
- [ ] 4.7 — Add product selection interface
- [ ] 4.8 — Implement review state interactions using demo data

**Deliverable:** A functional order-review experience.

# Phase 5 — Backend and core data model

**Goal:** Introduce persistent application data and a backend API.

- [ ] 5.1 — Initialize the selected Python backend
- [ ] 5.2 — Configure application settings and environment
- [ ] 5.3 — Configure PostgreSQL connection
- [ ] 5.4 — Define the initial database schema
- [ ] 5.5 — Implement order and line-item models
- [ ] 5.6 — Implement database migrations
- [ ] 5.7 — Create order API endpoints
- [ ] 5.8 — Connect frontend orders list to the API
- [ ] 5.9 — Connect order details page to the API

**Deliverable:** Persistent orders and a working frontend/backend connection.

# Phase 6 — Document intake and extraction

**Goal:** Accept supported order documents and convert them into structured data.

- [ ] 6.1 — Define document intake and processing contracts
- [ ] 6.2 — Implement document upload endpoint
- [ ] 6.3 — Validate file types and file sizes
- [ ] 6.4 — Store uploaded files using the approved storage approach
- [ ] 6.5 — Create document processing states
- [ ] 6.6 — Implement PDF text extraction for selected formats
- [ ] 6.7 — Implement XLSX parsing
- [ ] 6.8 — Normalize extracted order header fields
- [ ] 6.9 — Normalize extracted line items
- [ ] 6.10 — Validate extracted data and expose missing fields
- [ ] 6.11 — Connect upload and processing results to the UI

**Deliverable:** Uploading supported documents and producing structured order drafts.

**Important:** Begin with approved synthetic or otherwise explicitly authorised test documents. OCR and external LLM processing are separate decisions, not automatic requirements.

# Phase 7 — Product catalogue and matching

**Goal:** Match incoming order line items against a customer's product catalogue.

- [ ] 7.1 — Define catalogue data model
- [ ] 7.2 — Implement catalogue import
- [ ] 7.3 — Create catalogue overview interface
- [ ] 7.4 — Implement exact SKU matching
- [ ] 7.5 — Implement deterministic description-based matching where justified
- [ ] 7.6 — Return multiple candidates for ambiguous matches
- [ ] 7.7 — Expose matching evidence and unresolved cases
- [ ] 7.8 — Allow employees to select the correct catalogue item
- [ ] 7.9 — Preserve human-confirmed product mappings

**Deliverable:** Catalogue matching with visible uncertainty and human resolution.

# Phase 8 — Validation, correction, and approval

**Goal:** Make order review safe and auditable.

- [ ] 8.1 — Define mandatory order fields
- [ ] 8.2 — Implement order-level validation
- [ ] 8.3 — Implement line-item validation
- [ ] 8.4 — Prevent approval when blocking errors remain
- [ ] 8.5 — Preserve original extracted values and human corrections
- [ ] 8.6 — Implement explicit employee approval
- [ ] 8.7 — Implement order state transitions
- [ ] 8.8 — Record approval and correction history
- [ ] 8.9 — Verify that reprocessing cannot silently overwrite corrections

**Deliverable:** A controlled order-review and approval workflow.

# Phase 9 — CSV export and MVP completion

**Goal:** Produce an approved order in the format required by the pilot customer.

- [ ] 9.1 — Define configurable CSV export structure
- [ ] 9.2 — Implement export validation
- [ ] 9.3 — Generate CSV for approved orders
- [ ] 9.4 — Implement CSV download
- [ ] 9.5 — Record export status
- [ ] 9.6 — Prevent export of unapproved or invalid orders
- [ ] 9.7 — Test the complete workflow from upload to CSV
- [ ] 9.8 — Verify error handling and recovery paths
- [ ] 9.9 — Complete MVP acceptance review

**Deliverable:** End-to-end MVP workflow.

# Phase 10 — Pilot readiness and deployment

**Goal:** Prepare the validated application for a controlled customer pilot.

- [ ] 10.1 — Implement approved authentication requirements
- [ ] 10.2 — Review access control and file access boundaries
- [ ] 10.3 — Review secrets and environment configuration
- [ ] 10.4 — Define retention and deletion behaviour
- [ ] 10.5 — Configure production logging and monitoring
- [ ] 10.6 — Prepare backup and recovery approach
- [ ] 10.7 — Verify hosting region and approved data-processing setup
- [ ] 10.8 — Prepare deployment configuration
- [ ] 10.9 — Run pilot-readiness review
- [ ] 10.10 — Obtain explicit approval before deployment and customer-data processing

**Deliverable:** Pilot-ready application with documented limitations and operating procedures.

---

## Optional AI enhancement — separate approval gate

AI assistance is not a prerequisite for building the initial interface, order workflow, deterministic parsing, or validation.

After testing deterministic extraction and matching, evaluate whether AI is justified:

- [ ] AI-1 — Define the exact extraction problem that deterministic parsing cannot solve
- [ ] AI-2 — Approve provider, data flow, and test-data handling
- [ ] AI-3 — Define strict structured-output schema
- [ ] AI-4 — Run a controlled comparison against manually verified ground truth
- [ ] AI-5 — Evaluate field-level errors, latency, and cost
- [ ] AI-6 — Integrate only if results justify the additional complexity

AI output must always be validated and presented as untrusted data until confirmed.

## Progress tracking

A checkbox marked `[x]` means Cursor has implemented the subphase and submitted it for review. It does not by itself mean the work has been accepted.

A phase is complete only after all its subphases have been reviewed and accepted.

**Current state:**
- Completed phases: 0
- Current phase: 0 — Project baseline and technical decisions
- Current subphase: 0.1 — Repository review
- Application implementation: Not started
- MVP: Not completed

**Primary completion target:** Phase 9 — End-to-end MVP.  
**Pilot target:** Phase 10 — Pilot readiness and deployment.