# Project: vocab-agent-v2
AI vocabulary tutor for English learners (words by level, simple-English explanations, sentence checking, lookup), plus an eval of its sentence judge.
Current goal (Sample 4 "Production and Cost" of the author's AI-engineering learning plan): turn the terminal agent into a public web app with separate user accounts and a known, reduced cost per word cycle.

## Stack & rules
- Python 3.12+ (README); code lives in `backend/` (`app/`, `evals/`, `scripts/`, `data/`, `output/`). `frontend/` is empty for now (React app planned).
- Run from `backend/` as modules (e.g. `python -m app.main`); paths centralised in `app/paths.py`.
- Deps: `requests`, `python-dotenv` (`backend/requirements.txt`). Keys and `DATABASE_URL` in `backend/.env` (see `.env.example`).
- Stack and reasons (details in docs/decisions/):
  - Raw HTTP to the Claude Messages API, no SDK: a rule of the learning plan, to see what the SDK would hide (0001).
  - Default model `claude-haiku-5-5` via env var `Model`; reason: no data (0002).
  - FastAPI backend + React frontend: common in real jobs (0003).
  - PostgreSQL on Neon, real accounts with hashed passwords: permanent free database (0004).
  - Hosting on Render free web service with Docker; Hugging Face Spaces rejected (Docker Spaces need a paid plan) (0005).
  - Cost tracked per call inside `call_model`, to `output/cost_log.jsonl`, per word cycle, learning sessions only (0006-0008).
- Inferred stack choices (seen in code, reasons unknown): Merriam-Webster Learner's Dictionary for `lookup_word`; JSON files for word list and progress; in-memory per-learner conversations (`app/sessions.py`); LLM judge eval with 200 labelled cases.

## Project memory protocol
Protocol version: 4

"Memory files" = docs/, AGENTS.md, CLAUDE.md.
"Last memory commit" = the most recent commit whose message starts
with "docs: session wrap", "docs: add project memory",
"docs: update memory protocol", or "initial commit + project memory".

Session start:
- Read docs/STATE.md before doing anything.
- If codebase-memory-mcp is available, re-index this project with it
  (changes may have been made while no agent was running).
- If no memory commit exists yet, tell me the memory files have not
  been committed and continue.
- Otherwise run `git status` and `git log` since the last memory
  commit, ignoring memory files. If there are code changes that
  STATE.md's "In progress" section doesn't already mention, say the
  last session may not have been wrapped and ask if I want to wrap
  it first. It's a question, not a fact; continue if I say no.

During work:
- For code-structure questions (what calls what, what a change
  affects), use codebase-memory-mcp tools if available.
- When a real decision is made (tech choice, design, tradeoff,
  rejected approach), create docs/decisions/NNNN-short-title.md.

Session end procedure (when I say "wrap up" or run /wrap-project):
1. Date: use today's date from context; if unsure, `date +%F` (bash)
   or `Get-Date -Format yyyy-MM-dd` (PowerShell).
2. Collect changes since the last memory commit: `git status`,
   `git log`, `git diff --stat`, and this conversation (new chat:
   git only). Open full diffs only for files that matter.
   If there are no code changes AND nothing worth recording was
   discussed (decisions, plans, problems), tell me and stop.
   A planning-only session still gets wrapped.
3. Safety check: list the uncommitted files. Flag anything large,
   generated, or secret-looking (.env, keys, worlds, builds) and
   tell me to add it to .gitignore instead of committing it.
4. Record decisions made since the last memory commit that aren't
   recorded yet as docs/decisions/NNNN-short-title.md (next free
   number). If one replaces an old decision, change only the old
   file's Status line to "superseded by NNNN".
5. Rewrite docs/STATE.md to the current state (under ~40 lines).
   Keep every still-open item (unfinished work, next steps, known
   problems); remove only finished items, which belong in LOG.md.
6. Add a new entry at the TOP of docs/LOG.md.
7. Show me a 3-line summary. Do NOT stage, commit, or push. Tell me:
   a. Uncommitted code files (if any): I commit them myself with my
      own message. Commit these FIRST.
   b. Memory files to commit SECOND, with the exact message
      "docs: session wrap YYYY-MM-DD" (used as-is; the session-start
      check depends on it).

Rules:
- Never run `git add`, `git commit`, or `git push`. I review,
  commit, and push myself. Tell me the files and the commit message.
  Read-only git commands (status, log, diff) are fine.
- Only project information here. No personal info, no secrets.
- Project details live only in this repo. Do not copy them into any
  personal memory tool; at most a one-line pointer to this repo.
- Never invent reasons or history. Unknown = "no data".
