# BiyoRaad - Smart Water Finder - Somaliland

BiyoRaad is designed for community water information in **Somaliland**. The project does not seed regions, water sources or reports; administrators must add real records. The map's starting view is configured around Hargeisa, but water-source markers use only saved database coordinates.

The existing HTML, CSS and JavaScript frontend is served by Django. Authentication, locations, water sources, community reports and role-based dashboards use Django and SQLite.

## Run the Django project
From the `BiyoRaad-Smart-Water-Finder` project folder, run:

```powershell
.\biyoraad\venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000. Register a Community Member account on the Register page. Passwords and login sessions are managed by Django.

To assign Administrator or Water Officer roles, create a Django superuser with `.\biyoraad\venv\Scripts\python.exe manage.py createsuperuser`, sign in at `/admin/`, and change the user's Profile role.

An internet connection is needed for Bootstrap, icons, fonts, Leaflet, Chart.js and map tiles, which load from CDNs.

## Pages (16)
index, about, register, login, dashboard, sources, map, source-details (?id=), report, my-reports, profile, admin, manage-sources, manage-locations, manage-reports, contact.

## Structure
```
index.html, *.html     pages (shared shell: #nav, #side, #foot)
assets/css/style.css   theme (blue/teal variables at top)
assets/js/data.js      map starting view and legacy demo references
assets/js/i18n.js      English / Somali dictionary (generated; edit keys freely)
assets/js/core.js      navbar, sidebar, footer, toast, and form handling
assets/js/pages.js     one function per page (data-page attribute on <body>)
```

## Maps and OpenStreetMap labels
Maps open centred on Hargeisa (`SL_CENTER`, `SL_ZOOM` in `data.js`). Water-source markers come from the SQLite API and use each source's saved coordinates and availability. Region and status filters are available. Tiles, place names and borders are drawn by OpenStreetMap and are **not controlled by this project**, so labels such as country names may differ from local naming.

## Sample data
Legacy sample arrays remain in `assets/js/data.js` but are not used to populate page content. The homepage, About counts, dashboards, report pages, staff review, source listing and map use API/database data. Add real regions, districts and towns in Django Admin before adding water sources or reports; no locations, sources or reports are seeded.

## Language
EN / SO switch in the navbar; choice is saved. Add text with `data-i18n="key"` and a key in `i18n.js`.

## Current backend scope
- Django renders the existing HTML pages and serves their assets without changing the visual design.
- Django handles registration, login, logout, profile updates and password changes.
- `GET /api/regions/`, `/api/districts/?region=<id>`, `/api/towns/?district=<id>` and `/api/locations/` provide public location data. Region, district and town create/update/delete endpoints require an Administrator.
- `/api/water-sources/` provides database-backed water-source listing, search and filters. Administrators and Water Officers can add or update sources; only Administrators can delete them.
- `/api/reports/` requires login: Community Members submit and view only their own reports; Administrators and Water Officers view all reports and may `PATCH` a report's status (`pending`, `under_review`, `resolved` or `rejected`).
- `/api/dashboard/` returns current database totals and chart counts. All roles see water-source statistics; community members see their own report counts, staff see all report counts, and only Administrators receive the registered-user total.
- The Administrator, Water Officer and Community Member dashboards load real data and refresh periodically while open.
