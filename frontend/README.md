# Frontend

This directory is the Order Desk user interface.

Approved stack for the local synthetic MVP:

- Vue 3
- TypeScript
- Vite

## Responsibility

The frontend owns screens and client-side interaction. It talks to the backend only through the documented REST API.

The frontend must not:

- open the database;
- read or write `storage/` or any other backend file store;
- decide whether an order can be approved or exported;
- treat client state as the source of truth for validation or status changes.

Business rules and authoritative state transitions stay in `backend/`.

## What exists after subphase 1.1

`src/` is the frontend source root. It is empty on purpose.

These are not created yet, and this subphase does not select them:

- package manager and dependency versions (task 1.2.1);
- TypeScript, Vite, and package scripts (tasks 1.2.2–1.2.4);
- lint, format, and type-check tools (subphase 1.4);
- API client and health-check screen (subphase 1.5);
- feature directories such as orders, documents, review, and export (the phases that build those screens).

The logical target for those later directories is section 5 of `docs/13_ARCHITECTURE_DECISIONS.md`.

## Local commands

No frontend command can be run from this directory yet. Dependencies are not installed, and no package manifest exists.

The intended workflow is documented in the repository `README.md` under **Local development**. The exact install, dev-server, and build commands stay pending tasks 1.2.1 and 1.2.4. Do not invent a package manager here.
