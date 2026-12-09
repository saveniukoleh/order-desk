# Order Desk

Order Desk is a planned web application for B2B distributors. It turns supported PDF and Excel order documents into structured order drafts that an employee can review, correct, approve, and export.

The repository contains the product and technical documentation, the completed Application Development Phase 1, and the start of subphase 2.1. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. The frontend uses npm, TypeScript, and Vite. The backend uses venv, pip, Django, Django REST Framework, and PostgreSQL. The frontend reaches `GET /api/v1/health/` through the Vite development proxy. No order functionality has been written. Subphase 2.1 is not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked. Subphase 2.2 is not started.

## Project overview

### What it is

Order Desk is an order-intake workspace. An employee uploads a customer order, the system extracts what it can, and the employee checks the result before anything is exported.

The employee stays in control. The system must not invent a customer, product, SKU, quantity, unit, price, or date. Extracted values, system suggestions, and human-confirmed values stay distinguishable. A later processing run must not silently replace a human correction.

The distributor’s existing ERP remains the system of record. Order Desk prepares a file. It does not create or post the order in the ERP.

### What problem it is intended to solve

The working hypothesis is that small and midsize wholesalers receive recurring orders as email attachments, then re-type them into an ERP. That work is slow, error-prone, and dependent on people who know each customer’s product names and codes.

This is a hypothesis. Customer demand, time savings, and willingness to pay are not yet validated. See `docs/01_PRODUCT_BRIEF.md` and `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md`.

### Who will use it

| Role | Role in the product |
|---|---|
| Daily user | Order-entry, inside-sales, customer-service, or sales-operations employee |
| Economic buyer | Operations manager, head of order processing, or managing director |
| Possible blocker | IT, ERP, or data-protection owner |

The first market hypothesis is Germany, then the wider DACH region. The first industry vertical has not been chosen. Candidate areas are building materials, electrical and industrial supplies, and general wholesale.

### What the MVP should do

The first working application is a local prototype that uses synthetic data:

1. Upload one text-based PDF or XLSX file.
2. Store the original file and create an order draft.
3. Extract header fields and line items from an explicitly defined synthetic layout.
4. Match the customer and products only when the match is unambiguous.
5. Show missing, ambiguous, and invalid values.
6. Let the employee correct the draft and choose the right catalogue item.
7. Validate the order on the server.
8. Require an explicit human approval.
9. Export an approved order as one fixed demonstration CSV.
10. Keep a history of processing, corrections, approval, and export.

The demonstration CSV is not a customer’s ERP import format. The customer continues the existing ERP import outside Order Desk.

### What is explicitly outside the MVP

- Direct integration with SAP, Microsoft Dynamics, Sage, DATEV, or any other ERP.
- Posting or submitting an order into an ERP.
- Automatic email inbox monitoring.
- OCR and scanned or image-only PDFs.
- External AI processing of documents.
- Support for arbitrary customer layouts.
- Multi-tenant SaaS, complex permissions, a mobile app, CRM, warehouse, inventory, procurement, analytics, or customer messaging.
- Production deployment and any use of real customer documents.

Real customer data, external AI or OCR, a customer pilot, and production use each need a separate approval. Those approvals are Gate B, Gate C, Gate E, and Gate F in `docs/10_DEVELOPMENT_PLAN.md`, Section 7.

## Documentation map

There is no file named `CURSOR_GUIDE.md` or `DEVELOPMENT_PLAN.md` at the repository root. The documents below are the current set.

| File | What it is for | What it contains | When to read it | Kind |
|---|---|---|---|---|
| `docs/01_PRODUCT_BRIEF.md` | Explain the product idea | Problem, users, value hypothesis, and positioning boundaries | First, before any scope or technical discussion | Requirements, still a hypothesis |
| `docs/02_MVP_SCOPE.md` | Bound the first release | Included workflow, exclusions, success measures, and pointers to the approval gates | Before accepting any feature or implementation task | Requirements |
| `docs/03_PRIMARY_WORKFLOW.md` | Describe how an order moves through the system | Happy path, exception paths, and order statuses. Transition tables are in the architecture document | Before reviewing workflow, validation, approval, or export behaviour | Requirements |
| `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md` | Record who the product might be sold to | Geography, verticals, ideal customer, interview questions, and unvalidated prices | During customer discovery, not as a source of build requirements | Hypotheses |
| `docs/05_TECHNICAL_DIRECTION.md` | Summarise the technical approach | Stack, data, processing, API, security, and testing direction | After the workflow, when a shorter technical summary is enough | Technical summary. The architecture document wins if they differ |
| `docs/06_VALIDATION_PLAN.md` | Plan customer learning | Interviews, sample data, a feasibility experiment, and go / no-go signals | When planning discovery or a pilot, not when writing prototype code | Process and research plan |
| `docs/07_OPEN_DECISIONS.md` | Stop open questions from becoming silent requirements | Decision register, implementation contracts, pilot decisions, and risks | Before approving a phase, and whenever a task looks under-specified | Decision log |
| `docs/08_GLOSSARY.md` | Keep names consistent | Distributor, customer, ShipTo, catalogue, provenance, and related terms | Whenever a term is unclear | Reference |
| `docs/09_AI_INSTRUCTIONS.md` | Tell ChatGPT and Cursor how to work | Roles, document authority, task rules, domain rules, and acceptance workflow | Before every Cursor task and before every implementation review | Implementation instructions |
| `docs/10_DEVELOPMENT_PLAN.md` | Set the strategic roadmap and authorisation boundaries | Prototype, functional MVP, pilot readiness, and Gates A–F | When deciding what is allowed, and when checking overall status | Strategy, gates, and status |
| `docs/11_CURSOR_TASK_PLAN.md` | Track discovery and product approval | Customer-discovery tasks and a short restatement of the gates | When planning interviews, samples, feasibility, or a pilot | Progress tracking for discovery |
| `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` | Control application implementation | Phases 0–14, task checklists, acceptance criteria, and engineering progress | Before choosing or accepting any implementation task | Implementation instructions and progress tracking |
| `docs/13_ARCHITECTURE_DECISIONS.md` | Hold the approved local technical contracts | Stack, fields, lifecycles, provenance storage, API, synthetic layouts, demonstration CSV, and security limits | Before any implementation task that touches behaviour | Approved specification for the local synthetic MVP |

## How to read the documentation

Read in this order when preparing for development:

1. This README.
2. `docs/01_PRODUCT_BRIEF.md`.
3. `docs/02_MVP_SCOPE.md`.
4. `docs/03_PRIMARY_WORKFLOW.md`.
5. `docs/08_GLOSSARY.md`, as terms come up.
6. `docs/10_DEVELOPMENT_PLAN.md`, especially Sections 3 and 7.
7. `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`, Section 8, then Phase 1.
8. `docs/13_ARCHITECTURE_DECISIONS.md`.
9. `docs/07_OPEN_DECISIONS.md`.
10. `docs/09_AI_INSTRUCTIONS.md`, before assigning work to Cursor.

Read `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md`, `docs/06_VALIDATION_PLAN.md`, and `docs/11_CURSOR_TASK_PLAN.md` when the work is customer discovery. Do not treat them as instructions for building the synthetic prototype.

`docs/05_TECHNICAL_DIRECTION.md` is a readable technical summary. It should match `docs/13_ARCHITECTURE_DECISIONS.md`. It is not a second architecture.

### Which document wins

- An explicit Product Owner decision overrides every document.
- `docs/02_MVP_SCOPE.md` limits what may be built.
- `docs/10_DEVELOPMENT_PLAN.md`, Section 7, is the only definition of Gates A–F.
- `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` controls the implementation sequence.
- `docs/13_ARCHITECTURE_DECISIONS.md` is the approved technical contract for the local synthetic MVP. It does not approve production architecture.
- `docs/03_PRIMARY_WORKFLOW.md` explains the workflow. Section 7 of the architecture document is the only state-transition table.
- `docs/07_OPEN_DECISIONS.md` lists what is still undecided. An open item is not a requirement.
- Market and pricing statements in `docs/04_CUSTOMER_AND_MARKET_HYPOTHESES.md` are hypotheses.

If two documents disagree, stop the affected work and resolve the disagreement. Do not let an implementation silently choose one side.

## How to work on the project

1. The Product Owner selects or approves the next task.
2. Cursor reads the relevant project documentation, especially the assigned subphase, the MVP scope, the workflow, the approved architecture contracts, and the open decisions.
3. Cursor implements one clearly scoped task and does not start the next subphase.
4. Cursor reports the changed files, the checks it ran, the results, and any limitations.
5. The Product Owner reviews the result. ChatGPT can review the diff against the task and the project rules.
6. The task is accepted before anyone moves forward. A Cursor completion report is not acceptance.

### Responsibilities

| Role | Responsibility |
|---|---|
| Product Owner | Chooses priority, approves scope and architecture, accepts or rejects work, and authorises real customer data, pilots, and production |
| ChatGPT | Prepares the task, checks documentation consistency, reviews the implementation, and recommends the next step |
| Cursor | Implements only the authorised task, follows the written rules, and reports what changed and what was verified |

Cursor must not commit, push, deploy, or expand the task unless the Product Owner explicitly asks for that.

## How to use the Development Plan

There are two plans. They are not interchangeable.

| Plan | Question it answers |
|---|---|
| `docs/10_DEVELOPMENT_PLAN.md` | What stage is the product in, and what is authorised? |
| `docs/12_APPLICATION_DEVELOPMENT_PLAN.md` | What is the next implementation task, and when is it done? |
| `docs/11_CURSOR_TASK_PLAN.md` | What still has to be learned from customers? |

`docs/11_CURSOR_TASK_PLAN.md` is not the coding checklist, despite the file name. Coding tasks are only in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`.

To find the current implementation stage, read Section 8 of `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`. The current phase is also restated near the end of `docs/11_CURSOR_TASK_PLAN.md` and in Section 11 of `docs/10_DEVELOPMENT_PLAN.md`.

A task entry is a checkbox with an ID such as `0.1.1`. The status marks are defined in Section 2.3 of the application plan:

| Mark | Meaning |
|---|---|
| `[ ]` | Not started |
| `[R]` | Ready |
| `[~]` | In progress |
| `[V]` | In review |
| `[x]` | Accepted by the Product Owner |
| `[B]` | Blocked |
| `[D]` | Deferred |

`[x]` means accepted after review. It does not mean Cursor finished the task. On a Phase 0 task, `[x]` means the documented decision is accepted. It does not mean application code exists.

Phase 0 of the application plan is the design and architecture baseline, not application implementation. The Product Owner has approved that baseline for the local synthetic MVP. Phase 0 checkboxes record accepted documentation. Task 0.2.4 is deferred to Phase 1.4. Deletion and retention, formerly task 0.7.6, is in Phase 11. Those deferred items do not block Phase 1.

Phase 1 is complete. The Product Owner has accepted subphases 1.1, 1.2, 1.3, 1.4, and 1.5. Do not reopen Phase 0 design. Phase 2 has started at subphase 2.1 only. That subphase is not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked. The next task is 2.1.5. Subphase 2.2 is not started.

Discovery tasks use a separate status list in `docs/11_CURSOR_TASK_PLAN.md`. Their Phase 0 is a product-baseline review. It is not the same Phase 0 as the application plan.

## How to use the Cursor Guide

The Cursor operating rules are `docs/09_AI_INSTRUCTIONS.md`. Cursor must follow that file on every implementation task.

In practice, Cursor should:

- implement one subphase from `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`;
- inspect the repository before editing;
- treat `docs/02_MVP_SCOPE.md`, `docs/03_PRIMARY_WORKFLOW.md`, and the approved architecture as the behaviour to build;
- use `docs/07_OPEN_DECISIONS.md` when a rule is missing;
- stop and report a conflict instead of inventing a business rule;
- keep human approval, provenance, and backend enforcement intact;
- use synthetic data only;
- report files, checks, results, limitations, and whether the acceptance criteria are met.

Cursor implements the next accepted coding subphase. The local behaviour is already specified. Cursor asks the Product Owner only when a decision is still open and actually blocks that subphase.

## Repository structure

Subphase 1.1 created the top-level split. Subphase 1.3 added `backend/config/`, `backend/manage.py`, and `backend/apps/health/` for the health endpoint. Each of those Python packages also contains `__init__.py`. Subphase 1.4 added the quality-check configuration and `backend/tests/test_health.py`. Subphase 1.5 added `frontend/src/api/` and `frontend/.env.example`. Subphase 2.1 added `backend/.env.example`, PostgreSQL settings, and `backend/apps/health/migrations/0001_initial.py`. That subphase is not accepted. Nested feature and domain directories stay in the logical target in `docs/13_ARCHITECTURE_DECISIONS.md`, section 5, and are added when the phase that needs them begins.

```text
order-desk/
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   │   ├── client.ts
│   │   │   ├── config.ts
│   │   │   └── health.ts
│   │   ├── App.vue
│   │   ├── main.ts
│   │   └── vite-env.d.ts
│   ├── .env.example
│   ├── eslint.config.js
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   ├── tsconfig.app.json
│   ├── tsconfig.node.json
│   ├── vite.config.ts
│   ├── .prettierrc.json
│   ├── .prettierignore
│   └── README.md
├── backend/
│   ├── apps/
│   │   └── health/
│   │       ├── migrations/
│   │       │   └── 0001_initial.py
│   │       ├── apps.py
│   │       ├── urls.py
│   │       └── views.py
│   ├── config/
│   │   ├── asgi.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── tests/
│   │   └── test_health.py
│   ├── .env.example
│   ├── manage.py
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   ├── requirements.txt
│   └── README.md
├── storage/
│   └── .gitkeep
├── docs/
├── .gitignore
└── README.md
```

`frontend/node_modules/` and `frontend/dist/` exist only after install and build. `backend/.venv/` exists only after the virtual environment is created. Git ignores them.

| Path | Role |
|---|---|
| `frontend/` | Vue 3, TypeScript, and Vite. User interface and client-side interaction only. Calls the backend through the documented REST API. |
| `frontend/src/` | Frontend source root. Entry `main.ts`, the connection screen, and `api/` for the base URL and Fetch client. |
| `backend/` | Python, Django, Django REST Framework, and PostgreSQL. Domain logic, persistence, document processing, validation, export, and the REST API. Subphase 1.3 added the project entry point, environment-based settings, and `GET /api/v1/health/`. Subphase 1.4 added Ruff, pytest, and one health test. Subphase 2.1 replaced the temporary SQLite setting with PostgreSQL and added an empty initial migration. That subphase is not accepted. |
| `storage/` | Local original-document files, outside the frontend tree. The backend will own access. Uploaded files are gitignored; `.gitkeep` stays. |
| `docs/` | Existing product and technical documents. Preserved. |
| `.gitignore` | Ignores secrets, local `.env` files, dependency and build output, leftover SQLite files, and uploaded files. `backend/.env.example` stays in Git. |

`frontend/README.md` and `backend/README.md` state the same boundary next to each tree.

There is a minimal Django project. Its database setting is PostgreSQL, read from the environment. Containers and deployment configuration are not part of this foundation. During `npm run dev`, Vite proxies paths beginning with `/api` to `http://127.0.0.1:8000`. The proxy is not part of the production build.

## Local development

Run the frontend and the backend as two separate processes. This repository does not add a process manager, container, or other orchestration.

The frontend package manager is npm. Versions are pinned in `frontend/package.json` and `frontend/package-lock.json`.

### Frontend

Work in `frontend/`.

| Step | Command |
|---|---|
| Install dependencies | `npm install` |
| Lint | `npm run lint` |
| Format | `npm run format` |
| Check formatting | `npm run format:check` |
| Type check | `npm run type-check` |
| Start the development server | `npm run dev` |
| Production build | `npm run build` |
| Preview the production build | `npm run preview` |

Task 1.4 ran `npm install`, `npm run lint`, `npm run format:check`, `npm run type-check`, and `npm run build` from `frontend/`. All of those succeeded. There is no frontend test command.

The API base URL is `VITE_API_BASE_URL`. When it is unset, `frontend/src/api/config.ts` uses `/api/v1`. `frontend/.env.example` documents the variable. No secret is committed.

### Backend

Work in `backend/`. The package tools are `venv` and `pip`. Versions are pinned in `backend/requirements.txt`.

| Step | Command |
|---|---|
| Create the virtual environment | `python -m venv .venv` |
| Install runtime dependencies | `.venv\Scripts\python -m pip install -r requirements.txt` |
| Install development dependencies | `.venv\Scripts\python -m pip install -r requirements-dev.txt` |
| Lint | `.venv\Scripts\python -m ruff check .` |
| Check formatting | `.venv\Scripts\python -m ruff format --check .` |
| Format | `.venv\Scripts\python -m ruff format .` |
| Test | `.venv\Scripts\python -m pytest` |
| Django system check | `.venv\Scripts\python manage.py check` |
| Apply migrations | `.venv\Scripts\python manage.py migrate` |
| Show migration status | `.venv\Scripts\python manage.py showmigrations` |
| Roll back the empty health migration | `.venv\Scripts\python manage.py migrate health zero` |
| Start the development server | `.venv\Scripts\python manage.py runserver 127.0.0.1:8000` |

The commands above are the Windows commands. Python 3.11.0 was the interpreter used for subphases 1.3 and 1.4. The server listens on `127.0.0.1:8000`. `GET http://127.0.0.1:8000/api/v1/health/` returns HTTP 200 and `{"status": "ok"}`. The health endpoint does not query the database. `runserver` still requires a reachable PostgreSQL database, because Django checks migrations before it listens.

Task 1.4 installed `requirements-dev.txt`, then ran `ruff check`, `ruff format --check`, and `pytest` from `backend/`. Lint and formatting passed. The health test passed.

Subphase 2.1 ran `ruff check`, `ruff format --check`, `pytest`, `manage.py check`, and `makemigrations --check --dry-run`. Those passed. `migrate`, `showmigrations`, and rollback were not run. See `backend/README.md` for the database commands that still have to be run by hand.

### Database and storage

PostgreSQL is the local database. Django's built-in PostgreSQL backend is configured from `DJANGO_DB_NAME`, `DJANGO_DB_USER`, `DJANGO_DB_PASSWORD`, `DJANGO_DB_HOST`, and `DJANGO_DB_PORT`. Copy `backend/.env.example` to `backend/.env` and replace the placeholders. The password has no default. Host and port default to `127.0.0.1` and `5432`. The database name and user default to `order_desk` only when those variables are unset. There is no SQLite fallback.

This machine already has PostgreSQL 17.4, service `postgresql-x64-17`. The exact Windows commands for inspecting or creating a dedicated database, applying migrations, inspecting status, and rolling them back are in `backend/README.md`. Subphase 2.1 did not create that database and did not verify `migrate` or rollback.

`storage/` is only a local directory for original files. Nothing in the current backend reads or writes documents there.

### Expected workflow

1. Prepare the local PostgreSQL database and run `migrate` before starting Django. The commands are in `backend/README.md`. They were not verified in subphase 2.1.
2. Start the backend from `backend/` with `runserver 127.0.0.1:8000`.
3. From `frontend/`, run `npm run dev` in a second terminal. Vite prints its local URL. The default port is 5173.
4. Open that URL. The screen requests `GET /api/v1/health/` through the development proxy.

With Django running, the screen shows `Backend connected.` A request to `/api/v1/health/` on the Vite origin returns HTTP 200 and `{"status": "ok"}`. While the request is in flight, the screen shows `Checking connection.` If Django is stopped, the proxy fails, or the body is not `{"status": "ok"}`, the screen shows `Backend unavailable. The backend cannot be reached.` It does not show a stack trace. Stop both processes when the check is finished.

`npm run preview` does not apply the development proxy. Use `npm run dev` for this check.

Quality-check commands are in the frontend and backend tables above. Run them from `frontend/` and `backend/` respectively.

## Current project status

Updated on 7 December 2026 for subphase 2.1. Backend checks for this subphase were `ruff check`, `ruff format --check`, `pytest`, `manage.py check`, and `makemigrations --check --dry-run`. All of those succeeded. `pytest` did not log in to PostgreSQL. `migrate` and rollback were not run. The subphase 1.5 frontend smoke check is unchanged: `GET /api/v1/health/` through Vite returned HTTP 200 with `{"status": "ok"}`.

| Area | Actual state |
|---|---|
| Documentation | `README.md` and `docs/01` through `docs/13` are preserved. Live status records Phase 1 as complete and subphase 2.1 as not accepted |
| Subphase 1.1 | Accepted by the Product Owner |
| Phase 0 | Design baseline accepted in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`. Checkboxes there record accepted documentation, not code. Task 0.2.4 is deferred to Phase 1.4. Deletion and retention is in Phase 11. Neither blocks Phase 1 |
| Phase 1 | Complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted |
| Phase 2 | Started only at subphase 2.1. Not accepted. Tasks 2.1.1–2.1.4 are in review. Task 2.1.5 is blocked. Subphase 2.2 is not started |
| Frontend | Vue 3.5.47, TypeScript 5.9.3, and Vite 8.4.1, managed with npm. ESLint, Prettier, and vue-tsc are configured. The API base URL defaults to `/api/v1`. The development server proxies `/api` to `http://127.0.0.1:8000`. Lint, format check, type check, and the production build succeeded in subphase 1.5 |
| Backend | Python 3.11.0, Django 5.2.20, Django REST Framework 3.18.3, and psycopg 3.3.9, managed with venv and pip. PostgreSQL settings and an empty initial migration are in review. Lint, format check, the health test, and `manage.py check` passed. Migration apply and rollback were not verified |
| Discovery tasks | All checkboxes in `docs/11_CURSOR_TASK_PLAN.md` are open |
| Gate A | Synthetic-data development is authorised. Real customer data, external AI or OCR, a customer pilot, and production remain unauthorised |
| Gates B, C, D, E, and F | Not authorised or not accepted |

### What remains to be built

A verified local PostgreSQL migration cycle, then order workspace, upload, extraction, matching, review, approval, CSV export, and operational controls. The local prototype does not include login. Authentication is required before any shared or hosted use. The frontend calls only the health endpoint. The backend exposes only that endpoint. Subphase 2.2 is not started.

### What is already decided

The local stack, field dictionary, matching rules, state transitions, provenance storage, API contracts, two synthetic layouts, and the demonstration CSV are written in `docs/13_ARCHITECTURE_DECISIONS.md`. Phase 1 is complete. Subphases 1.1, 1.2, 1.3, 1.4, and 1.5 are accepted. PostgreSQL is configured in the backend and is not yet verified by a migration cycle. No order behaviour has been written.

### Next practical task

Phase 1 is complete. Subphase 2.1 is not accepted.

The next implementation task is **2.1.5 — Verify migration and rollback behaviour in development** in `docs/12_APPLICATION_DEVELOPMENT_PLAN.md`. It is blocked until a dedicated local PostgreSQL database is available. Tasks 2.1.1–2.1.4 are in review. Do not start subphase 2.2.

The approved stack is Vue 3, TypeScript, Vite, Python, Django, Django REST Framework, PostgreSQL, and local file storage behind a storage interface.
