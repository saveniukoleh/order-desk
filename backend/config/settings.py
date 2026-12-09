"""Environment-based Django settings for the local backend.

PostgreSQL is required. Settings are read from the process environment.
If backend/.env exists, values in that file fill only variables that are
not already set. There is no SQLite fallback. The health endpoint does not
query the database. Starting the development server still needs a reachable
PostgreSQL database, because Django checks migrations before it listens.
"""

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent


def _load_env_file(path):
    if not path.is_file():
        return
    # utf-8-sig accepts a file saved with a BOM by Windows editors.
    text = path.read_text(encoding="utf-8-sig")
    for line_number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("export "):
            stripped = stripped[len("export ") :].strip()
        if "=" not in stripped:
            raise ImproperlyConfigured(
                f"Invalid line {line_number} in {path}: expected NAME=VALUE."
            )
        name, value = stripped.split("=", 1)
        name = name.strip()
        value = value.strip()
        if not name or not name.replace("_", "").isalnum() or name[:1].isdigit():
            raise ImproperlyConfigured(
                f"Invalid variable name on line {line_number} in {path}."
            )
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1]
        os.environ.setdefault(name, value)


_load_env_file(BASE_DIR / ".env")


def _env_bool(name, default):
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _configured_database():
    """Build the PostgreSQL connection. Missing or placeholder values fail here."""
    defaults = {
        "DJANGO_DB_NAME": "order_desk",
        "DJANGO_DB_USER": "order_desk",
        "DJANGO_DB_HOST": "127.0.0.1",
        "DJANGO_DB_PORT": "5432",
    }
    values = {}
    for name, default in defaults.items():
        if name not in os.environ:
            values[name] = default
            continue
        value = os.environ[name].strip()
        if value == "":
            raise ImproperlyConfigured(
                f"{name} is set but empty. "
                f"Unset it to use the local default {default!r}, "
                "or set the local PostgreSQL value. "
                "The backend does not fall back to SQLite."
            )
        values[name] = value

    if (
        "DJANGO_DB_PASSWORD" not in os.environ
        or os.environ["DJANGO_DB_PASSWORD"].strip() == ""
    ):
        raise ImproperlyConfigured(
            "PostgreSQL configuration is incomplete. "
            "Set DJANGO_DB_PASSWORD in the environment or in backend/.env. "
            "Copy backend/.env.example and replace the placeholder values. "
            "The backend does not fall back to SQLite."
        )
    values["DJANGO_DB_PASSWORD"] = os.environ["DJANGO_DB_PASSWORD"].strip()

    placeholders = [
        name for name, value in values.items() if value.startswith("replace-with-")
    ]
    if placeholders:
        raise ImproperlyConfigured(
            "PostgreSQL configuration still contains example placeholders in "
            + ", ".join(placeholders)
            + ". Replace them with the local database values. "
            "The backend does not fall back to SQLite."
        )

    port_raw = values["DJANGO_DB_PORT"]
    if not port_raw.isdigit() or not 1 <= int(port_raw) <= 65535:
        raise ImproperlyConfigured(
            "DJANGO_DB_PORT must be an integer from 1 to 65535. "
            f"The current value is {port_raw!r}."
        )

    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": values["DJANGO_DB_NAME"],
        "USER": values["DJANGO_DB_USER"],
        "PASSWORD": values["DJANGO_DB_PASSWORD"],
        "HOST": values["DJANGO_DB_HOST"],
        "PORT": port_raw,
    }


SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "").strip() or (
    "local-development-only-insecure-secret-key"
)
DEBUG = _env_bool("DJANGO_DEBUG", True)

if "DJANGO_ALLOWED_HOSTS" in os.environ:
    ALLOWED_HOSTS = [
        host.strip()
        for host in os.environ["DJANGO_ALLOWED_HOSTS"].split(",")
        if host.strip()
    ]
else:
    ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

INSTALLED_APPS = [
    "rest_framework",
    "apps.health.apps.HealthConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = []

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

DATABASES = {"default": _configured_database()}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

REST_FRAMEWORK = {
    "COMPACT_JSON": False,
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    "DEFAULT_PARSER_CLASSES": [
        "rest_framework.parsers.JSONParser",
    ],
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
    "UNAUTHENTICATED_USER": None,
    "UNAUTHENTICATED_TOKEN": None,
}
