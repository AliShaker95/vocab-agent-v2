# Log (newest on top)

## 2026-12-09
- Did: added psycopg (+ binary, tzdata) to requirements; ran `schema.sql` on Neon; wrote `backend/db/seed_words.py` and loaded the 434 words; `backend/test_db.py` row-count check (temporary).
- Decisions: none new.
- Left open: password hashing, tokens vs sessions; Python DB code to replace `known_words.json` and in-memory sessions; delete `test_db.py`.

## 2026-12-08
- Did: planned the step 3 database; wrote `backend/db/schema.sql` (users, words, user_words, conversations, messages).
- Decisions: 0013 raw SQL via psycopg, no ORM; 0014 five-table design; 0015 messages stored as full JSONB blocks; 0016 fixed vocab list (434 words, loaded once).
- Left open: password hashing, tokens vs sessions; psycopg not yet in requirements; schema not confirmed run on Neon; words load script not written.

## 2026-12-01
- Did: added project memory (AGENTS.md, CLAUDE.md, docs/STATE.md, docs/LOG.md, docs/decisions/). Existing project with 42 commits; state filled from code, README, git history and the author's notes on goal, plan and decisions.
- Decisions: recorded 0001-0012 (raw HTTP, default model, FastAPI + React, Neon Postgres, Render + Docker, cost tracking design, run_agent return shape, step 6 cost cuts, Sample 4 extension, step order).
- Left open: Postgres access method, password hashing, tokens vs sessions; reason for default model; whether generated result/log files stay tracked; README out of date; duplicate RESULTS.md.
