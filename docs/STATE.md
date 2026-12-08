# State (updated 2026-12-09)
## Status
- Sample 4 plan (in order, so nothing gets rebuilt; 0012): 1 Measure cost DONE · 2 Separate agent from terminal DONE · 3 Database IN PROGRESS · 4 UI · 5 Deploy · 6 Cut cost · 7 README / write-up.
- Working terminal agent (`backend/app`): tools `get_vocab`, `check_sentence` (LLM judge, saves learned words), `lookup_word` (Merriam-Webster).
- `sessions.handle_message(learner_id, text)` holds per-learner history in memory; `run_agent`/`handle_message` return `{"reply", "steps"}`.
- Judge eval: prompt v4 on claude-haiku-5-5 agrees on 195-197/200 (`backend/RESULTS.md`).
- Cost baseline (2026-11-10, claude-haiku-5-5, $0.10 in / $0.50 out per 1M tokens): 13 cycles, total $0.0224417, average $0.0017263 per cycle.

## In progress / unfinished
- Step 3 Database: Neon project (eu-central-1, Frankfurt), `DATABASE_URL` in `.env`. `backend/db/schema.sql` (5 tables, 0014; messages as role + content JSONB blocks, 0015) has been run on Neon. `backend/db/seed_words.py` has loaded the words table (434 words; checked with `backend/test_db.py`).
- `psycopg` + `psycopg-binary` 3.3.10 (and `tzdata`) added to `requirements.txt`.
- `backend/test_db.py` is a throwaway check script; the author plans to delete it.
- Decided: raw SQL via psycopg with %s placeholders, no ORM (0013); words table filled once from `vocab_list.json` (434 words), app never adds words (0016).
- Undecided: password-hashing method; tokens vs sessions for login.
- Generated files (`output/cost_log.jsonl`, `scripts/results/*.json`, `evals/results/evals_results.json`): keep tracked or ignore? no data (still tracked).

## Next steps
- Step 3: Python database code; replace `known_words.json` with user_words; move `sessions.py` history into conversations/messages.
- Step 4: React app in `frontend/`; stream live agent steps to the UI; send the dictionary audio link from code, not from the model (the model once mistyped the URL).
- Step 6: cheaper model for some calls, prompt caching, history trimming (keep tool_use/tool_result pairs together), each checked with the judge eval (0010); make the cycle counter per learner.

## Known problems
- Cycle counter in `cost_tracker.py` is global, not per learner.
- Unused `total_cycle_cost` in `cost_tracker.py`.
- README.md is out of date (flat layout, deleted `vocab_workflow.py`; misses `backend/`, `sessions.py`, `cost_tracker.py`, `paths.py`).
- `RESULTS.md` exists twice (`backend/` and `backend/docs/`, identical).
- Model env var is named `Model` (unusual casing).
- Judge is non-deterministic (spread ~2/200); agent-level behaviour only tested by hand.
