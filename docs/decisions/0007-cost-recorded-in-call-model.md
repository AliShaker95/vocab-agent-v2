# 0007: Record cost inside call_model, write JSON Lines
Status: active
Date: no data
Context: Every API call must be counted.
Decision: Record cost inside `call_model` and append it to `output/cost_log.jsonl`.
Alternatives: no data
Consequences: Cost logic is in one place and no call is missed. `scripts/summarize_costs.py` reads the log.
