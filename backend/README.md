# Backend

This directory is the Order Desk server application.

Approved stack for the local synthetic MVP:

- Python
- Django
- Django REST Framework
- PostgreSQL, connected in a later subphase
- local filesystem storage behind a storage boundary, with files kept in the repository `storage/` directory

## Responsibility

The backend owns domain logic, persistence, document processing, validation, and export. It implements the REST API.

The backend remains responsible for:

- order state transitions;
- validation;
- approval and export eligibility;
- whether a new extracted value may replace an existing value;
- access to the database and to original files in `storage/`.

The frontend must not bypass this boundary.

## What exists after subphase 1.1

This directory contains this boundary note only. Django is not initialized.

These are not created yet:

- Python project and dependency manifest (task 1.3.1);
- application entry point (task 1.3.2);
- environment-based settings (task 1.3.3);
- health endpoint (task 1.3.4);
- formatting, lint, and the test runner (subphase 1.4);
- PostgreSQL installation, connection, and migrations (subphase 2.1);
- domain apps such as customers, catalogue, orders, documents, processing, audit, and exports (the phases that implement those modules).

The logical target for those later directories is section 5 of `docs/13_ARCHITECTURE_DECISIONS.md`.

## Local commands

No backend command can be run from this directory yet. Dependencies are not installed, and there is no Django entry point.

The intended workflow is documented in the repository `README.md` under **Local development**. The exact virtual-environment, install, and server commands stay pending subphase 1.3. Database commands stay pending subphase 2.1.
