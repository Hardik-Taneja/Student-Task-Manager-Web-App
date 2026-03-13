from database import get_connection


class TaskModel:
    @staticmethod
    def create_task(title, description="", status="pending"):
        if status not in {"pending", "completed"}:
            raise ValueError("Status must be 'pending' or 'completed'")

        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)",
                (title, description, status),
            )
            conn.commit()
            return TaskModel.get_task_by_id(cursor.lastrowid)

    @staticmethod
    def get_all_tasks():
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT id, title, description, status, created_at FROM tasks ORDER BY id DESC"
            ).fetchall()
            return [TaskModel._row_to_dict(row) for row in rows]

    @staticmethod
    def get_task_by_id(task_id):
        with get_connection() as conn:
            row = conn.execute(
                "SELECT id, title, description, status, created_at FROM tasks WHERE id = ?",
                (task_id,),
            ).fetchone()
            return TaskModel._row_to_dict(row) if row else None

    @staticmethod
    def update_task(task_id, title=None, description=None, status=None):
        existing = TaskModel.get_task_by_id(task_id)
        if not existing:
            return None

        new_title = existing["title"] if title is None else title
        new_description = existing["description"] if description is None else description
        new_status = existing["status"] if status is None else status

        if new_status not in {"pending", "completed"}:
            raise ValueError("Status must be 'pending' or 'completed'")

        with get_connection() as conn:
            conn.execute(
                "UPDATE tasks SET title = ?, description = ?, status = ? WHERE id = ?",
                (new_title, new_description, new_status, task_id),
            )
            conn.commit()

        return TaskModel.get_task_by_id(task_id)

    @staticmethod
    def delete_task(task_id):
        with get_connection() as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            return cursor.rowcount > 0

    @staticmethod
    def _row_to_dict(row):
        if row is None:
            return None
        return {
            "id": row["id"],
            "title": row["title"],
            "description": row["description"],
            "status": row["status"],
            "created_at": row["created_at"],
        }
