# 0003: FastAPI backend + React frontend
Status: active
Date: no data
Context: The terminal agent is being turned into a public web app (Sample 4).
Decision: Split the repo into `backend/` (FastAPI) and `frontend/` (React).
Alternatives: no data
Consequences: Chosen because this stack is common in real jobs. The agent must be callable without the terminal (done: `sessions.handle_message`).
