# 0008: Log cost only during learning sessions
Status: active
Date: no data
Context: Eval and test scripts also call the model.
Decision: Calls in cycle 0 (eval and test scripts) are not logged; only learning sessions are.
Alternatives: no data
Consequences: Scripts don't pollute the cost baseline.
