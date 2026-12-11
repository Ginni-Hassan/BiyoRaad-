# BiyoRaad – Smart Water Finder

BiyoRaad is a Django web application for finding registered water sources in Somaliland. People can check source locations and reported availability, view them on a map, and submit community reports. Authorized staff manage locations, water sources, and report status.

The project uses SQLite for local development and does not seed sample locations, sources, or reports. Add real location records before entering water sources.

## Main features

- User registration, login, logout, and profile updates using Django authentication.
- Three user roles with server-side access checks.
- Searchable and filterable water-source API and web pages.
- Administrator-managed regions, districts, and towns with cascading location selectors.
- Leaflet map with database-backed markers, region/status filters, and source-detail popups.
- Community report submission and private report history.
- Staff report review and status updates.
- Database-backed dashboards with role-scoped report statistics and charts.
- English and Somali interface text.

## Technologies

- Python and Django 6.1.3
- Django REST Framework 3.18.3
- SQLite
- HTML, CSS, JavaScript, and Bootstrap 5
- Leaflet and OpenStreetMap
- Chart.js
- Bootstrap Icons and Google Fonts

The frontend libraries and map tiles load from CDNs, so an internet connection is needed for those assets.

## Project structure

```text
manage.py
requirements.txt
config/
    settings.py
    urls.py
biyoraad/
    __init__.py
    accounts/
    dashboard/
    locations/
    reports/
    water_sources/
    assets/
        css/style.css
        js/core.js
        js/data.js
        js/i18n.js
        js/pages.js
    *.html
db.sqlite3             local database; ignored by Git
```

## Installation and local setup

Run these commands from the project root in PowerShell:

```powershell
python -m venv biyoraad\venv
.\biyoraad\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000. Register a Community Member account from the website. Use the Django superuser credentials only for local administration; do not put passwords in source files or README examples.

For local development, Django generates a temporary secret key when `DJANGO_SECRET_KEY` is not set. This key changes when the process restarts and must not be used for a deployed environment.

### Production configuration

Before deploying, set a private `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG` to `false`, and provide the deployment host names in `DJANGO_ALLOWED_HOSTS` as a comma-separated list. For example, in PowerShell:

```powershell
$env:DJANGO_DEBUG = "false"
$env:DJANGO_ALLOWED_HOSTS = "example.org,www.example.org"
$env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(64))"
```

When debug is disabled, Django requires the secret and host list, enables secure session and CSRF cookies, HTTPS redirection, and HSTS. Serve the application behind HTTPS. Keep `.env`, database files, and virtual environments out of version control.

The deployment check can warn that HSTS is not enabled for subdomains and browser preload. Those options are intentionally left disabled until every subdomain is confirmed to use HTTPS and the domain owner chooses to request preload.

## User roles

| Role | Main permissions |
| --- | --- |
| Administrator | Manage regions, districts, towns, and water sources; delete sources; review all reports and update status; view organization-wide dashboards and registered-user totals. |
| Water Officer | Add and update water sources; review all reports and update status; view staff dashboard totals. Cannot delete sources or manage locations. |
| Community Member | Browse sources and maps; submit reports and view only their own report history and dashboard report totals. |

The Administrator role can be assigned to a user's Profile in Django Admin. A superuser is treated as an Administrator.

## API overview

All API routes are under `/api/`. APIs use Django session authentication for protected operations; unsafe requests require CSRF protection.

| Endpoint | Access and purpose |
| --- | --- |
| `GET /api/regions/` | Public list of regions. Administrators can create, edit, or delete. |
| `GET /api/districts/?region=<id>` | Public districts, optionally filtered by region. Administrators can manage records. |
| `GET /api/towns/?district=<id>` | Public towns, optionally filtered by district. Administrators can manage records. |
| `GET /api/locations/` | Public nested region/district/town options for cascading selectors. |
| `/api/water-sources/` | Public list, search, filters, and detail reads; Administrators and Water Officers can create/update; only Administrators can delete. |
| `/api/reports/` | Community Members submit and view only their own reports; Administrators and Water Officers view all reports and update status. |
| `GET /api/dashboard/` | Authenticated role-based counts, charts, recent reports, and sources needing attention. Only Administrators receive the user total. |

Water-source filters include `search`, `source_type`, `availability_status`, and `region`. Report statuses are `pending`, `under_review`, `resolved`, and `rejected`.

## Checks and tests

```powershell
python manage.py check
python manage.py test
python manage.py makemigrations --check --dry-run
```

The automated tests cover authentication, role permissions, location management, water-source CRUD, report submission/history/status updates, and dashboard data scoping.
