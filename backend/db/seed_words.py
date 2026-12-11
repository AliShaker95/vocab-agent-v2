import json

from app.paths import DATA_DIR
from db.db import get_connection
from dotenv import load_dotenv

load_dotenv()
conn = get_connection()

VOCAB_FILE = DATA_DIR / "vocab_list.json"

with open(VOCAB_FILE, encoding="utf-8") as f:
    vocab = json.load(f)


for level, words in vocab.items():
    for word in words:
        conn.execute(
            "INSERT INTO words (word, level) VALUES (%s, %s) ON CONFLICT (word) DO NOTHING", (word, level)
        )

conn.commit()
conn.close()