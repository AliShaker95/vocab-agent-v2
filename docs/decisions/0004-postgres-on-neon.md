# 0004: PostgreSQL on Neon with real accounts
Status: active
Date: no data
Context: The web app needs separate user accounts and per-user progress.
Decision: Use PostgreSQL hosted on Neon, with real accounts and hashed passwords.
Alternatives: no data
Consequences: Chosen because Neon is a permanent free database. Project is in eu-central-1 (Frankfurt). `known_words.json` and in-memory sessions will move into the database. Hashing method and login mechanism are still undecided.
