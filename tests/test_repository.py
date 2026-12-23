"""Tests for the repository layer."""

from taskflow.repository import (
    add_task,
    clear_completed,
    delete_task,
    edit_task,
    list_tasks,
    mark_completed,
)


def test_add_and_list_task(tmp_db_path) -> None:
    """Adding a task makes it appear in the pending list."""
    task = add_task("Buy milk", tmp_db_path)
    assert task.id is not None
    assert task.description == "Buy milk"
    assert task.status == "pending"
    assert task.created_at is not None

    tasks = list_tasks(include_completed=False, db_path=tmp_db_path)
    assert len(tasks) == 1
    assert tasks[0].id == task.id


def test_list_excludes_completed_by_default(tmp_db_path) -> None:
    """Completed tasks are not listed unless include_completed=True."""
    task = add_task("Do laundry", tmp_db_path)
    mark_completed(task.id, db_path=tmp_db_path)

    pending = list_tasks(include_completed=False, db_path=tmp_db_path)
    assert len(pending) == 0

    all_tasks = list_tasks(include_completed=True, db_path=tmp_db_path)
    assert len(all_tasks) == 1
    assert all_tasks[0].is_completed


def test_mark_completed(tmp_db_path) -> None:
    """mark_completed flips status and sets completed_at."""
    task = add_task("Write code", tmp_db_path)
    updated = mark_completed(task.id, db_path=tmp_db_path)

    assert updated is not None
    assert updated.status == "completed"
    assert updated.completed_at is not None

    # Calling again on same id returns the completed task (still works)
    again = mark_completed(task.id, db_path=tmp_db_path)
    assert again is not None


def test_mark_completed_unknown_id(tmp_db_path) -> None:
    """mark_completed returns None for a nonexistent id."""
    assert mark_completed(9999, db_path=tmp_db_path) is None


def test_edit_task(tmp_db_path) -> None:
    """edit_task updates the description."""
    task = add_task("Old description", tmp_db_path)
    updated = edit_task(task.id, "New description", db_path=tmp_db_path)

    assert updated is not None
    assert updated.description == "New description"
    assert updated.id == task.id


def test_edit_task_unknown_id(tmp_db_path) -> None:
    """edit_task returns None for a nonexistent id."""
    assert edit_task(9999, "whatever", db_path=tmp_db_path) is None


def test_delete_task(tmp_db_path) -> None:
    """delete_task removes the task."""
    task = add_task("To be deleted", tmp_db_path)
    assert delete_task(task.id, db_path=tmp_db_path) is True

    tasks = list_tasks(include_completed=True, db_path=tmp_db_path)
    assert len(tasks) == 0


def test_delete_task_unknown_id(tmp_db_path) -> None:
    """delete_task returns False for a nonexistent id."""
    assert delete_task(9999, db_path=tmp_db_path) is False


def test_clear_completed(tmp_db_path) -> None:
    """clear_completed removes all completed tasks and returns the count."""
    t1 = add_task("Task one", tmp_db_path)
    t2 = add_task("Task two", tmp_db_path)
    add_task("Task three", tmp_db_path)
    mark_completed(t1.id, db_path=tmp_db_path)
    mark_completed(t2.id, db_path=tmp_db_path)

    count = clear_completed(db_path=tmp_db_path)
    assert count == 2

    remaining = list_tasks(include_completed=True, db_path=tmp_db_path)
    assert len(remaining) == 1
    assert remaining[0].description == "Task three"
