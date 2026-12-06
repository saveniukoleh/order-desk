# Backend

This directory is the Order Desk server application.

Approved stack for the local synthetic MVP:

- Python
- Django
- Django REST Framework
- PostgreSQL, connected in a later subphase
- local filesystem storage behind a storage boundary, with files kept in the repository `storage/` directory

Package installation uses the standard library `venv` and `pip`. Poetry, uv, and other package managers are not used.

Selected direct versions, also pinned in `requirements.txt`:

| Package | Version | Role |
|---|---|---|
| `Django` | 5.2.20 | Web framework |
| `djangorestframework` | 3.18.3 | REST API |

These versions were selected for the local interpreter, Python 3.11.0. Django 5.2.20 requires Python >= 3.10. Django REST Framework 3.18.3 requires Django >= 5.2. `pip` also installed the Django dependencies `asgiref` 3.13.0, `sqlparse` 0.6.1, and `tzdata` 2026.6. Those transitive packages are not pinned.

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

Subphase 1.3 initialized a minimal Django project. `config/` is the configuration package. `apps/health/` is the only application module, and it serves the health endpoint.

```text
backend/
├── apps/
│   └── health/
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
├── manage.py
├── pyproject.toml
├── requirements-dev.txt
├── requirements.txt
└── README.md
```

Each package also has an empty `__init__.py`. `pyproject.toml` configures Ruff and pytest. It is not a second package manager. `tests/test_health.py` checks `GET /api/v1/health/` only. It does not use the database.

Not created yet:

- PostgreSQL installation, connection, and migrations (subphase 2.1);
- domain apps such as customers, catalogue, orders, documents, processing, audit, and exports (the phases that implement those modules).

The logical target for those later directories is section 5 of `docs/13_ARCHITECTURE_DECISIONS.md`.

`.venv/` is the local virtual environment. `.gitignore` excludes it, along with `.pytest_cache/`, `.ruff_cache/`, and `db.sqlite3` if Django creates that file.

## Environment variables

Settings are read with the Python standard library `os.environ`. No environment-management package is installed. No secret is committed.

| Variable | Local default when unset | Meaning |
|---|---|---|
| `DJANGO_SECRET_KEY` | `local-development-only-insecure-secret-key` | Django secret key. The default is for this local project only. Set a real value before any shared or hosted use. |
| `DJANGO_DEBUG` | `true` | Django debug mode. `1`, `true`, `yes`, and `on` are true. Any other non-empty value is false. |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated host names. An empty value allows no host. |

The development server is started on `127.0.0.1` only. Do not bind it to `0.0.0.0`.

The Vite development server proxies paths beginning with `/api` to `http://127.0.0.1:8000` and preserves the path. Keep this process on port 8000 at that address so the proxy can reach `GET /api/v1/health/`. CORS is not configured. The browser calls the frontend origin.

`config/settings.py` keeps Django's SQLite backend as a temporary framework default. PostgreSQL is subphase 2.1. The health endpoint does not query the database. `runserver` still opens SQLite, because Django checks migrations before it listens, and that check creates a gitignored `db.sqlite3` file. No migrations are defined and none were run.

## Health endpoint

`GET /api/v1/health/`

No request body. HTTP 200 returns:

```json
{"status": "ok"}
```

`Content-Type` is `application/json`. The endpoint has no authentication and no business logic.

## Local commands

Run these from `backend/` on Windows. `python` is the Python 3.11.0 interpreter used to create the environment.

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
| Start the development server | `.venv\Scripts\python manage.py runserver 127.0.0.1:8000` |

Task 1.3.5 ran the runtime install, `manage.py check`, and a controlled `runserver` on `127.0.0.1:8000`. The system check reported no issues. `GET http://127.0.0.1:8000/api/v1/health/` returned HTTP 200, `Content-Type: application/json`, and the body `{"status": "ok"}`. The server was then stopped.

Task 1.4 installed `requirements-dev.txt`, then ran `ruff check`, `ruff format --check`, and `pytest` from `backend/`. Lint and formatting passed. The one health test passed. Database commands belong to subphase 2.1.
