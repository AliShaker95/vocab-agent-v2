# 0016: Vocab list stays fixed
Status: active
Date: 2026-12-08
Context: The words table needs content, and the app could in principle add new words.
Decision: Fill the words table once from `vocab_list.json` (434 words). The app never adds words.
Alternatives: AI-chosen words (possible experiment after Sample 4).
Consequences: Keeps the evals and the cost baseline valid. Needs a one-time load script.
