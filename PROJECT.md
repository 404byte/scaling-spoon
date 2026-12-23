# TaskFlow — CLI Task Manager

## Overview

TaskFlow is a command-line task management application written in Python. It lets users create, list, update, and complete tasks stored in a local SQLite database. The goal is a clean, fast, offline-first task manager with a simple but extensible design.

## Goals

- Single-file installable CLI (`taskflow`)
- Persistent storage via SQLite (no external server required)
- Rich terminal output with colors and tables
- Extensible command structure (add, list, done, delete, edit)
- Well-tested with unit tests
- Type hints throughout

## Features

### Core commands
- `taskflow add "Task description"` — create a new task
- `taskflow list` — list all pending tasks (optionally `--all` to include completed)
- `taskflow done <id>` — mark a task as completed
- `taskflow delete <id>` — remove a task
- `taskflow edit <id> "New description"` — update a task description
- `taskflow clear` — remove all completed tasks

### Task attributes
- `id` — auto-incrementing integer
- `description` — task text
- `status` — `pending` or `completed`
- `created_at` — timestamp
- `completed_at` — timestamp (null until completed)

### Output
- Color-coded status (green for completed, yellow for pending)
- Table formatting for list view
- Summary counts at the bottom

## Tech Stack

- Language: Python 3.10+
- CLI framework: `typer` (or `click`)
- Database: `sqlite3` (stdlib)
- Rich output: `rich`
- Testing: `pytest`
- Packaging: `pyproject.toml` with console script entry point

## Project Structure

```
taskflow/
  __init__.py
  cli.py        # Typer CLI commands
  db.py         # SQLite connection + schema
  models.py     # Task dataclass / model
  repository.py # CRUD operations
tests/
  test_db.py
  test_repository.py
  test_cli.py
pyproject.toml
README.md
```

## Milestones

1. Scaffold project + `pyproject.toml` with entry point
2. Implement SQLite schema + repository layer
3. Implement CLI commands (add, list, done, delete, edit, clear)
4. Add rich output formatting
5. Write unit tests + achieve high coverage
6. Package and test installation via `pip install -e .`

## Success Criteria

- `taskflow add`, `list`, `done`, `delete`, `edit`, `clear` all work
- Tasks persist across CLI invocations
- `pytest` passes with >= 80% coverage
- `pip install -e .` makes `taskflow` available on PATH
