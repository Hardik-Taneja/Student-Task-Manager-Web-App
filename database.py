import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(BASE_DIR, "database")
DB_PATH = os.path.join(DB_DIR, "tasks.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs(DB_DIR, exist_ok=True)
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending', 'completed')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        # Backward compatibility for older schema that used "completed".
        columns = [row[1] for row in conn.execute("PRAGMA table_info(tasks)").fetchall()]
        if "status" not in columns:
            conn.execute(
                "ALTER TABLE tasks ADD COLUMN status TEXT NOT NULL DEFAULT 'pending'"
            )
        if "completed" in columns:
            conn.execute(
                "UPDATE tasks SET status = CASE WHEN completed = 1 THEN 'completed' ELSE 'pending' END "
                "WHERE status NOT IN ('pending', 'completed') OR status IS NULL"
            )
        conn.commit()
