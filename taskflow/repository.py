"""CRUD operations for tasks."""

import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from taskflow.db import get_connection
from taskflow.models import Task


def add_task(description: str, db_path: Path | None = None) -> Task:
    """Insert a new pending task and return it with its assigned id."""
    now = datetime.now(timezone.utc).isoformat()
    conn = get_connection(db_path)
    try:
        cursor = conn.execute(
            "INSERT INTO tasks (description, status, created_at) VALUES (?, ?, ?)",
            (description, "pending", now),
        )
        conn.commit()
        task_id = cursor.lastrowid
        return Task(id=task_id, description=description, status="pending", created_at=now)
    finally:
        conn.close()


def list_tasks(include_completed: bool = False, db_path: Path | None = None) -> list[Task]:
    """Return all tasks, optionally including completed ones."""
    conn = get_connection(db_path)
    try:
        if include_completed:
            rows = conn.execute(
                "SELECT id, description, status, created_at, completed_at FROM tasks ORDER BY id"
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, description, status, created_at, completed_at FROM tasks "
                "WHERE status = 'pending' ORDER BY id"
            ).fetchall()
        return [_row_to_task(row) for row in rows]
    finally:
        conn.close()


def get_task(task_id: int, db_path: Path | None = None) -> Task | None:
    """Return the task with the given id, or None if not found."""
    conn = get_connection(db_path)
    try:
        row = conn.execute(
            "SELECT id, description, status, created_at, completed_at FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()
        return _row_to_task(row) if row else None
    finally:
        conn.close()


def mark_completed(task_id: int, db_path: Path | None = None) -> Task | None:
    """Mark the task with the given id as completed. Returns the updated task or None."""
    now = datetime.now(timezone.utc).isoformat()
    conn = get_connection(db_path)
    try:
        cursor = conn.execute(
            "UPDATE tasks SET status = 'completed', completed_at = ? WHERE id = ?",
            (now, task_id),
        )
        if cursor.rowcount == 0:
            return None
        conn.commit()
        task = get_task(task_id, db_path)
        return task
    finally:
        conn.close()


def edit_task(task_id: int, description: str, db_path: Path | None = None) -> Task | None:
    """Update the description of the task with the given id. Returns the updated task or None."""
    conn = get_connection(db_path)
    try:
        cursor = conn.execute(
            "UPDATE tasks SET description = ? WHERE id = ?",
            (description, task_id),
        )
        if cursor.rowcount == 0:
            return None
        conn.commit()
        return get_task(task_id, db_path)
    finally:
        conn.close()


def delete_task(task_id: int, db_path: Path | None = None) -> bool:
    """Delete the task with the given id. Returns True if a row was deleted."""
    conn = get_connection(db_path)
    try:
        cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()


def clear_completed(db_path: Path | None = None) -> int:
    """Delete all completed tasks. Returns the number of rows deleted."""
    conn = get_connection(db_path)
    try:
        cursor = conn.execute("DELETE FROM tasks WHERE status = 'completed'")
        conn.commit()
        return cursor.rowcount
    finally:
        conn.close()


def _row_to_task(row: sqlite3.Row) -> Task:
    return Task(
        id=row["id"],
        description=row["description"],
        status=row["status"],
        created_at=row["created_at"],
        completed_at=row["completed_at"],
    )
