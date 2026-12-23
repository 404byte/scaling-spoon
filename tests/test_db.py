"""Tests for the database module."""

import sqlite3
from pathlib import Path

from taskflow.db import DEFAULT_DB_PATH, get_connection


def test_get_connection_creates_schema(tmp_db_path: Path) -> None:
    """Opening a connection creates the tasks table."""
    conn = get_connection(tmp_db_path)
    try:
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='tasks'"
        ).fetchall()
        assert len(tables) == 1
    finally:
        conn.close()


def test_get_connection_row_factory(tmp_db_path: Path) -> None:
    """Connections use sqlite3.Row as row factory."""
    conn = get_connection(tmp_db_path)
    try:
        assert conn.row_factory is sqlite3.Row
    finally:
        conn.close()


def test_default_db_path_is_home_based() -> None:
    """The default database path lives under the user home directory."""
    assert DEFAULT_DB_PATH == Path.home() / ".taskflow" / "tasks.db"
