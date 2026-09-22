import sqlite3
from pathlib import Path

DB_PATH = Path('memory.db')

def get_connection():
    """Create a connection to the memory database."""

    connection = sqlite3.connect(DB_PATH, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_memory_database():
    """Create the memories table if it does not already exist."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS memories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL,
        memory_type TEXT NOT NULL,
        importance INTEGER NOT NULL DEFAULT 3,
        source_thread_id TEXT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
        )
        """
    )

    connection.commit()
    connection.close()