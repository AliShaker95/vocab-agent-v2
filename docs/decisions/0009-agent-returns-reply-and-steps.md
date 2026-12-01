# 0009: run_agent / handle_message return {"reply", "steps"}
Status: active
Date: no data
Context: A UI will show the agent's progress.
Decision: `run_agent` and `handle_message` return a dict with `reply` and `steps`.
Alternatives: no data
Consequences: The UI can show progress (step 4 plans to stream live steps).
