# 0015: Messages stored as full blocks
Status: active
Date: 2026-12-08
Context: Conversation history moves from `sessions.py` memory into the messages table.
Decision: Store each message as role + content JSONB holding the full content blocks (text, tool_use, tool_result), not plain text.
Alternatives: Plain-text history (rejected for step 3: it would cut cost but also change what the model sees).
Consequences: Step 3 only moves storage; model behaviour and the cost baseline stay comparable. Plain-text history is a possible step 6 experiment, measured separately.
