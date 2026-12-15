
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "data" / "memory.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def init_db():
    connection = get_connection()

    try:
        connection.executescript("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (conversation_id)
                    REFERENCES conversations(id)
                    ON DELETE CASCADE
            );
        """)

        connection.commit()

    finally:
        connection.close()


def create_conversation(title):
    connection = get_connection()

    try:
        cursor = connection.execute(
            "INSERT INTO conversations (title) VALUES (?)",
            (title,)
        )

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def save_message(conversation_id, role, content):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO messages
            (conversation_id, role, content)
            VALUES (?, ?, ?)
            """,
            (conversation_id, role, content)
        )

        connection.commit()

    finally:
        connection.close()


def get_messages(conversation_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT role, content
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id ASC
            """,
            (conversation_id,)
        )

        return [
            {"role": role, "content": content}
            for role, content in cursor.fetchall()
        ]

    finally:
        connection.close()


def list_conversations():
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            SELECT id, title, created_at
            FROM conversations
            ORDER BY id DESC
            """
        )

        return cursor.fetchall()

    finally:
        connection.close()


def save_turn(conversation_id, user_content, assistant_content):
    connection = get_connection()

    try:
        connection.executemany(
            """
            INSERT INTO messages
            (conversation_id, role, content)
            VALUES (?, ?, ?)
            """,
            [
                (conversation_id, "user", user_content),
                (conversation_id, "assistant", assistant_content)
            ]
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

if __name__ == "__main__":
    init_db()
    print(f"Database inizializzato: {DB_PATH}")
