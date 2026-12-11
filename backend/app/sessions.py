from db.db import get_connection

from app.agent import run_agent

conversations = {}


def handle_message(user_id: int, text: str) -> dict:
    """Add the learner's message to their conversation, run the agent on it, and return the reply and steps."""
    with get_connection() as conn:

        if user_id not in conversations:
            conversations[user_id] = []

        history = conversations[user_id]

        history.append({"role": "user", "content": text})

        results = run_agent(history, conn, user_id)

        return results
