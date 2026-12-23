"""Tests for the CLI layer."""

from typer.testing import CliRunner

from taskflow.cli import app

runner = CliRunner()


def test_add_task(tmp_db_path, monkeypatch) -> None:
    """`taskflow add` creates a task and prints confirmation."""
    monkeypatch.setenv("TASKFLOW_DB", str(tmp_db_path))
    result = runner.invoke(app, ["add", "Buy milk"])
    assert result.exit_code == 0
    assert "Added task" in result.output
    assert "Buy milk" in result.output


def test_list_tasks(tmp_db_path, monkeypatch) -> None:
    """`taskflow list` prints a table of tasks."""
    monkeypatch.setenv("TASKFLOW_DB", str(tmp_db_path))
    runner.invoke(app, ["add", "First task"])
    runner.invoke(app, ["add", "Second task"])

    result = runner.invoke(app, ["list"])
    assert result.exit_code == 0
    assert "First task" in result.output
    assert "Second task" in result.output


def test_mark_done(tmp_db_path, monkeypatch) -> None:
    """`taskflow done` marks a task completed."""
    monkeypatch.setenv("TASKFLOW_DB", str(tmp_db_path))
    runner.invoke(app, ["add", "To complete"])

    # Find the id of the added task
    from taskflow.repository import list_tasks

    tasks = list_tasks(include_completed=True, db_path=tmp_db_path)
    task_id = tasks[0].id

    result = runner.invoke(app, ["done", str(task_id)])
    assert result.exit_code == 0
    assert "completed" in result.output


def test_delete_task(tmp_db_path, monkeypatch) -> None:
    """`taskflow delete` removes a task."""
    monkeypatch.setenv("TASKFLOW_DB", str(tmp_db_path))
    runner.invoke(app, ["add", "To delete"])

    from taskflow.repository import list_tasks

    tasks = list_tasks(include_completed=True, db_path=tmp_db_path)
    task_id = tasks[0].id

    result = runner.invoke(app, ["delete", str(task_id)])
    assert result.exit_code == 0
    assert "Deleted" in result.output

    remaining = list_tasks(include_completed=True, db_path=tmp_db_path)
    assert len(remaining) == 0


def test_edit_task(tmp_db_path, monkeypatch) -> None:
    """`taskflow edit` updates a task description."""
    monkeypatch.setenv("TASKFLOW_DB", str(tmp_db_path))
    runner.invoke(app, ["add", "Original"])

    from taskflow.repository import list_tasks

    tasks = list_tasks(include_completed=True, db_path=tmp_db_path)
    task_id = tasks[0].id

    result = runner.invoke(app, ["edit", str(task_id), "Updated"])
    assert result.exit_code == 0
    assert "Updated" in result.output


def test_clear_completed(tmp_db_path, monkeypatch) -> None:
    """`taskflow clear` removes completed tasks."""
    monkeypatch.setenv("TASKFLOW_DB", str(tmp_db_path))
    runner.invoke(app, ["add", "To clear"])
    runner.invoke(app, ["add", "To keep"])

    from taskflow.repository import list_tasks, mark_completed

    tasks = list_tasks(include_completed=True, db_path=tmp_db_path)
    mark_completed(tasks[0].id, db_path=tmp_db_path)

    result = runner.invoke(app, ["clear"])
    assert result.exit_code == 0
    assert "Cleared" in result.output

    remaining = list_tasks(include_completed=True, db_path=tmp_db_path)
    assert len(remaining) == 1
    assert remaining[0].description == "To keep"
