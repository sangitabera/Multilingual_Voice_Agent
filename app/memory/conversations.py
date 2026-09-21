import sqlite3
from datetime import datetime
from pathlib import Path


DB_PATH = Path("conversations.db")


def get_connection():
    return sqlite3.connect(
        DB_PATH,
        check_same_thread=False,
    )


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS conversations (
            thread_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )

    connection.commit()
    connection.close()


def create_conversation(
    thread_id: str,
    title: str = "New Conversation",
):

    now = datetime.now().isoformat()

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT OR IGNORE INTO conversations
        (
            thread_id,
            title,
            created_at,
            updated_at
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            thread_id,
            title,
            now,
            now,
        ),
    )

    connection.commit()
    connection.close()


def update_conversation(
    thread_id: str,
    title: str | None = None,
):

    now = datetime.now().isoformat()

    connection = get_connection()

    cursor = connection.cursor()

    if title:

        cursor.execute(
            """
            UPDATE conversations
            SET title = ?,
                updated_at = ?
            WHERE thread_id = ?
            """,
            (
                title,
                now,
                thread_id,
            ),
        )

    else:

        cursor.execute(
            """
            UPDATE conversations
            SET updated_at = ?
            WHERE thread_id = ?
            """,
            (
                now,
                thread_id,
            ),
        )

    connection.commit()
    connection.close()


def get_conversations():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            thread_id,
            title,
            created_at,
            updated_at
        FROM conversations
        ORDER BY updated_at DESC
        """
    )

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "thread_id": row[0],
            "title": row[1],
            "created_at": row[2],
            "updated_at": row[3],
        }
        for row in rows
    ]


def delete_conversation(
    thread_id: str,
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM conversations
        WHERE thread_id = ?
        """,
        (thread_id,),
    )

    connection.commit()
    connection.close()