"""Command-line interface for TaskFlow."""

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from taskflow.repository import (
    add_task,
    clear_completed,
    delete_task,
    edit_task,
    list_tasks,
    mark_completed,
)


def _db_path() -> Path | None:
    """Resolve the database path from the TASKFLOW_DB env var or default."""
    import os

    env_path = os.environ.get("TASKFLOW_DB")
    return Path(env_path) if env_path else None


app = typer.Typer(help="TaskFlow — a command-line task manager.")
console = Console()


def _db_path_option() -> Path | None:
    return None


@app.command()
def add(description: str) -> None:
    """Add a new task."""
    task = add_task(description, db_path=_db_path())
    console.print(f"Added task [green]{task.id}[/green]: {task.description}")


@app.command(name="list")
def list_tasks_cmd(
    all: bool = typer.Option(False, "--all", help="Include completed tasks"),
) -> None:
    """List tasks."""
    tasks = list_tasks(include_completed=all, db_path=_db_path())
    table = Table(title="Tasks")
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Description", style="white")
    table.add_column("Status", style="white")

    for task in tasks:
        status_style = "green" if task.is_completed else "yellow"
        table.add_row(
            str(task.id), task.description, f"[{status_style}]{task.status}[/{status_style}]"
        )

    console.print(table)
    console.print(f"Total: [bold]{len(tasks)}[/bold]")


@app.command()
def done(task_id: int) -> None:
    """Mark a task as completed."""
    task = mark_completed(task_id, db_path=_db_path())
    if task is None:
        console.print(f"[red]Task {task_id} not found.[/red]")
        raise typer.Exit(1)
    console.print(f"Marked task [green]{task.id}[/green] as completed: {task.description}")


@app.command()
def delete(task_id: int) -> None:
    """Delete a task."""
    if delete_task(task_id, db_path=_db_path()):
        console.print(f"Deleted task [green]{task_id}[/green].")
    else:
        console.print(f"[red]Task {task_id} not found.[/red]")
        raise typer.Exit(1)


@app.command()
def edit(task_id: int, description: str) -> None:
    """Edit a task description."""
    task = edit_task(task_id, description, db_path=_db_path())
    if task is None:
        console.print(f"[red]Task {task_id} not found.[/red]")
        raise typer.Exit(1)
    console.print(f"Edited task [green]{task.id}[/green]: {task.description}")


@app.command()
def clear() -> None:
    """Remove all completed tasks."""
    count = clear_completed(db_path=_db_path())
    console.print(f"Cleared [green]{count}[/green] completed task(s).")


if __name__ == "__main__":
    app()
