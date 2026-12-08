# 0014: Database design with five tables
Status: active
Date: 2026-12-08
Context: Step 3 moves `known_words.json` and in-memory sessions into Postgres, with separate user accounts.
Decision: Five tables: users, words, user_words, conversations, messages. A user has many conversations; each conversation has many messages. user_words has UNIQUE (user_id, word_id). The schema is in `backend/db/schema.sql`.
Alternatives: no data
Consequences: A learned word is stored once per user (with the sentence). Users keep past conversations instead of one in-memory history.
