README.md (suggested content — brief)
Include in each repo a README explaining:

Setup commands (venv, pip install -r requirements.txt).

Environment variables:

DATABASE_URL (postgres/mysql)

SECRET_KEY

for Google OAuth: GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET

How to run the server: uvicorn src.main:app --reload --port 8000

How to import Postman collection and example calls.

For assignment 2: mention schema.sql and scheduler behavior (daily +5 at 00:00 UTC).

Report / Explanation (short summary you can put into report.md)
Suggested contents:

Design choices

FastAPI chosen for performance & fast development.

JWT via python-jose to protect API; tokens carry sub=user_id.

Passwords hashed using bcrypt (passlib).

SQLAlchemy ORM (simple, widely used). schema.sql included for manual DB creation or review.

Scheduler using APScheduler (AsyncIOScheduler) to run daily jobs at midnight UTC (cron).

Admin-only POST /api/schema/apply for dynamic schema updates (dangerous — restricted to admin).

Security considerations

Secure SECRET_KEY required in production.

schema/apply must be heavily restricted; prefer migration tooling (Alembic) in real apps.

Google OAuth uses OIDC via authlib — ensure redirect URIs and consent screen are configured properly.

Testing

Postman collections included. Show authorized vs unauthorized calls (e.g., try /api/posts without token → 401).

Limitations & next steps

Add migrations (Alembic), role-based access control, logging, unit tests, and Dockerfile + CI.

Extra tips & common gotchas
If you use PostgreSQL locally, create DB first: createdb lawvriksh_auth etc.

With sqlite use sqlite:///./dev.db for quick local testing.

Make sure SECRET_KEY is long & random in production.

When using uvicorn --reload, startup event will create tables automatically via Base.metadata.create_all(); for production use migrations.

To verify scheduler is running, either set a test job to run every minute, or inspect logs for apscheduler job scheduling.

Deliverables checklist (what to commit to each repo)
For backend-intern-auth

src/ directory with files (main.py, database.py, models.py, auth.py, routers/)

README.md with setup and Google OAuth steps

LawVriksh-auth.postman_collection.json in repo root

For backend-intern-credits

src/ directory with files (main.py, database.py, models.py, auth.py, routers/, scheduler.py)

schema.sql in repo root

README.md

LawVriksh-credits.postman_collection.json

(Optional) PDF snapshots/screenshots exported from Postman and schema diagram (e.g., draw.io / dbdiagram) and add to repo.