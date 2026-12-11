import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg.connect(os.environ["DATABASE_URL"])


def get_user_id(conn: psycopg.Connection, email: str):
    row = conn.execute("SELECT id FROM users WHERE email = %s", (email,)).fetchone()
    if row is None:
        raise ValueError("no user with that email")
    return row[0]


def get_unknown_words(conn: psycopg.Connection, user_id: int):
    """Return all words at the user's level that the user has not learned yet."""
    rows = conn.execute(
        """
        SELECT words.word FROM words
        JOIN users ON users.level = words.level
        WHERE users.id = %s
        AND NOT EXISTS (
            SELECT 1 FROM user_words
            WHERE user_words.word_id = words.id AND user_words.user_id = users.id
        )
        """,
        (user_id,),
    ).fetchall()
    return [row[0] for row in rows]


def save_known_word(
    conn: psycopg.Connection, user_id: int, word: str, sentence: str
) -> bool:
    """Save the word as learned. Return False if it isn't in the words table."""
    cursor = conn.execute(
        """
        INSERT INTO user_words (user_id, word_id, sentence)
        SELECT %s, id, %s FROM words WHERE word = %s
        ON CONFLICT (user_id, word_id) DO UPDATE SET sentence = EXCLUDED.sentence
        """,
        (user_id, sentence.strip(), word.strip().lower()),
    )
    return cursor.rowcount > 0
