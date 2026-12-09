# Backend

This directory is the Order Desk server application.

Approved stack for the local synthetic MVP:

- Python
- Django
- Django REST Framework
- PostgreSQL
- local filesystem storage behind a storage boundary, with files kept in the repository `storage/` directory

Package installation uses the standard library `venv` and `pip`. Poetry, uv, and other package managers are not used.

Selected direct versions, also pinned in `requirements.txt`:

| Package | Version | Role |
|---|---|---|
| `Django` | 5.2.20 | Web framework and migration system |
| `djangorestframework` | 3.18.3 | REST API |
| `psycopg[binary]` | 3.3.9 | PostgreSQL driver. Django 5.2.20 requires `psycopg` >= 3.1.8 |

These versions were selected for the local interpreter, Python 3.11.0. Django 5.2.20 requires Python >= 3.10 and PostgreSQL 14 or newer. Django REST Framework 3.18.3 requires Django >= 5.2. `psycopg` 3.3.9 requires Python >= 3.10. `pip` also installed the Django dependencies `asgiref` 3.13.0, `sqlparse` 0.6.1, and `tzdata` 2026.6, and the driver dependencies `psycopg-binary` 3.3.9 and `typing-extensions` 4.16.0. Those transitive packages are not pinned separately. The `[binary]` extra is what provides a Windows wheel. No second ORM is installed.

Development-only tools are pinned in `requirements-dev.txt`, which includes `requirements.txt`:

| Package | Version | Role |
|---|---|---|
| `ruff` | 0.17.6 | Lint and format |
| `pytest` | 9.2.0 | Test runner |
| `pytest-django` | 4.14.0 | Django integration for pytest |

`pytest` 9.2.0 and `pytest-django` 4.14.0 require Python >= 3.10. `pytest-django` 4.14.0 requires `pytest` >= 7. Ruff 0.17.6 supports Python 3.11. `pytest` also installed `colorama` 0.4.6, `iniconfig` 2.3.1, `packaging` 26.4, `pluggy` 1.7.0, and `pygments` 2.21.0. Those transitive packages are not pinned.

## Responsibility

The backend owns domain logic, persistence, document processing, validation, and export. It implements the REST API.

The backend remains responsible for:

- order state transitions;
- validation;
- approval and export eligibility;
- whether a new extracted value may replace an existing value;
- access to the database and to original files in `storage/`.

The frontend must not bypass this boundary.

## What this directory contains

Subphase 1.3 initialized a minimal Django project. `config/` is the configuration package. `apps/health/` is the only application module, and it serves the health endpoint. Subphase 2.1 points that project at PostgreSQL and adds an empty initial migration. It does not add domain models.

```text
backend/
├── apps/
│   └── health/
│       ├── migrations/
│       │   └── 0001_initial.py
│       ├── apps.py
│       ├── urls.py
│       └── views.py
├── config/
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tests/
│   └── test_health.py
├── .env.example
├── manage.py
├── pyproject.toml
├── requirements-dev.txt
├── requirements.txt
└── README.md
```

Each package also has an empty `__init__.py`, including `apps/health/migrations/`. `pyproject.toml` configures Ruff and pytest. It is not a second package manager. `tests/test_health.py` checks `GET /api/v1/health/` only. It does not use the database.

Not created yet:

- domain apps such as customers, catalogue, orders, documents, processing, audit, and exports (the phases that implement those modules).

The logical target for those later directories is section 5 of `docs/13_ARCHITECTURE_DECISIONS.md`.

`.venv/` is the local virtual environment. `.gitignore` excludes it, along with `.pytest_cache/`, `.ruff_cache/`, `.env`, and any leftover `*.sqlite3` file. `backend/.env.example` is committed. `backend/.env` is not.

## Environment variables

Settings are read with the Python standard library `os.environ`. If `backend/.env` exists, `config/settings.py` reads it and fills only variables that are not already set in the process environment. A value already set in the shell wins. No environment-management package is installed. No secret is committed.

Copy `backend/.env.example` to `backend/.env` and replace every placeholder. The example values are not a working database. Lines that start with `replace-with-` are rejected. Full-line comments are allowed. A value may be wrapped in one pair of single or double quotes.

| Variable | When unset | Meaning |
|---|---|---|
| `DJANGO_DB_NAME` | `order_desk` | PostgreSQL database name. Use a dedicated local development database. |
| `DJANGO_DB_USER` | `order_desk` | Login role for that database. |
| `DJANGO_DB_PASSWORD` | No default. Startup fails. | Password for `DJANGO_DB_USER`. Required. Do not commit it. |
| `DJANGO_DB_HOST` | `127.0.0.1` | Database host. |
| `DJANGO_DB_PORT` | `5432` | Database port, an integer from 1 to 65535. |
| `DJANGO_SECRET_KEY` | `local-development-only-insecure-secret-key` | Django secret key. The default is for this local project only. Set a real value before any shared or hosted use. |
| `DJANGO_DEBUG` | `true` | Django debug mode. `1`, `true`, `yes`, and `on` are true. Any other non-empty value is false. |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated host names. An empty value allows no host. |

An empty string does not select the default for a database variable. It is a configuration error. A missing or invalid database setting raises `ImproperlyConfigured` and names the problem. The backend does not fall back to SQLite.

The development server is started on `127.0.0.1` only. Do not bind it to `0.0.0.0`.

The Vite development server proxies paths beginning with `/api` to `http://127.0.0.1:8000` and preserves the path. Keep this process on port 8000 at that address so the proxy can reach `GET /api/v1/health/`. CORS is not configured. The browser calls the frontend origin.

`GET /api/v1/health/` does not query the database. `runserver` still connects to PostgreSQL, because Django checks migration history before it listens. Create the local database and run `migrate` before starting the server.

## Database

PostgreSQL is required. The engine is Django's built-in `django.db.backends.postgresql`. Schema changes use Django migrations only. Alembic is not used. Docker is not used.

This Windows machine already has PostgreSQL 17.4. The service `postgresql-x64-17` was running when subphase 2.1 was configured. Django 5.2 supports PostgreSQL 14 and newer. Do not install a second copy, and do not change the Windows service, for this project.

The commands in this section are the manual setup. Subphase 2.1 did not log in with a working password, did not create a role or database, and did not run `migrate` or a rollback. A connection attempt to `127.0.0.1:5432` as `order_desk` was rejected: password authentication failed for that user. Do not drop a role or database that already exists. Do not change a password unless you know the role is unused.

### Prepare the local database

Run this from `cmd.exe` or PowerShell. `psql` prompts for the password of the PostgreSQL superuser chosen when PostgreSQL was installed. That password is not stored in this repository.

```text
"C:\Program Files\PostgreSQL\17\bin\psql.exe" -h 127.0.0.1 -p 5432 -U postgres -d postgres
```

Inspect what is already there:

```text
\du
\l
```

If a dedicated development database and login role already exist, put those names and the existing password in `backend/.env`. Do not recreate them.

If no dedicated database exists, create one. Replace the password with a local password and do not commit it:

```text
CREATE ROLE order_desk WITH LOGIN PASSWORD 'choose-a-local-password';
CREATE DATABASE order_desk OWNER order_desk;
```

Leave `psql` with `\q`.

From `backend/`, create the local environment file and edit it:

```text
copy .env.example .env
```

Set `DJANGO_DB_NAME`, `DJANGO_DB_USER`, `DJANGO_DB_PASSWORD`, `DJANGO_DB_HOST`, and `DJANGO_DB_PORT` to that database. The host and port defaults are `127.0.0.1` and `5432`.

### Migrations

The installed project apps have no business models. `apps/health` has no `models.py`. `0001_initial` is an empty Django migration so the migration machinery has a first recorded step without inventing a table. Applying it creates Django's `django_migrations` table and records `health.0001_initial`. It creates no application table.

Run these from `backend/` after `backend/.env` exists. These commands were not verified against a logged-in database in subphase 2.1.

| Step | Command |
|---|---|
| Apply migrations | `.venv\Scripts\python manage.py migrate` |
| Show applied and unapplied migrations | `.venv\Scripts\python manage.py showmigrations` |
| Show the migration plan | `.venv\Scripts\python manage.py showmigrations --plan` |
| Check that model changes have a migration | `.venv\Scripts\python manage.py makemigrations --check --dry-run` |
| Roll back the empty health migration | `.venv\Scripts\python manage.py migrate health zero` |
| Apply it again | `.venv\Scripts\python manage.py migrate` |

`migrate health zero` removes the `health.0001_initial` row from `django_migrations`. The migration has no operations, so this rollback drops no application table. It does not delete the database or any data that a later phase may store. Do not run `flush`, `dropdb`, or delete the PostgreSQL data directory.

After a rollback, `showmigrations` should list `health.0001_initial` as unapplied. After the following `migrate`, it should list that migration as applied.

`makemigrations --check --dry-run` was run in subphase 2.1 and reported `No changes detected`. `showmigrations` and `migrate` were not completed because login failed.

## Health endpoint

`GET /api/v1/health/`

No request body. HTTP 200 returns:

```json
{"status": "ok"}
```

`Content-Type` is `application/json`. The endpoint has no authentication and no business logic. It does not query PostgreSQL.

## Local commands

Run these from `backend/` on Windows. `python` is the Python 3.11.0 interpreter used to create the environment. Database commands need `backend/.env` or the same variables in the process environment. `pytest` and `manage.py check` load settings, so they also require `DJANGO_DB_PASSWORD`, but the current health test does not open a database connection.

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
| Start the development server | `.venv\Scripts\python manage.py runserver 127.0.0.1:8000` |

Task 1.3.5 ran the runtime install, `manage.py check`, and a controlled `runserver` on `127.0.0.1:8000`. The system check reported no issues. `GET http://127.0.0.1:8000/api/v1/health/` returned HTTP 200, `Content-Type: application/json`, and the body `{"status": "ok"}`. The server was then stopped. That run still used the temporary SQLite setting. SQLite is no longer configured.

Task 1.4 installed `requirements-dev.txt`, then ran `ruff check`, `ruff format --check`, and `pytest` from `backend/`. Lint and formatting passed. The one health test passed.

Subphase 2.1 installed `psycopg` 3.3.9, then ran `ruff check`, `ruff format --check`, `pytest`, `manage.py check`, and `makemigrations --check --dry-run`. Lint, formatting, the health test, and the system check passed. `makemigrations --check --dry-run` reported no changes. `pytest` was given a dummy `DJANGO_DB_PASSWORD` and did not log in to PostgreSQL. Migration apply and rollback were not run.
