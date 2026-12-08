# 0013: Raw SQL through psycopg, no ORM
Status: active
Date: 2026-12-08
Context: Step 3 needs Python code that talks to the Neon Postgres database. The method was undecided (STATE 2026-12-01).
Decision: Use raw SQL through psycopg, no ORM. Values always go through %s placeholders, never string formatting.
Alternatives: SQLAlchemy (more common in Python jobs; to be learned later).
Consequences: Chosen because the author just learned SQL and the app is small. psycopg must be added to `backend/requirements.txt`. Placeholders guard against SQL injection.
