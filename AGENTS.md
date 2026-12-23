# AGENTS.md

## Project

TaskFlow — a command-line task manager written in Python. See `PROJECT.md` for the full specification.

## Tech Stack

- Language: Python 3.10+
- CLI framework: `typer`
- Rich terminal output: `rich`
- Database: `sqlite3` (stdlib)
- Testing: `pytest`
- Type checking: `mypy`
- Linting: `ruff`
- Packaging: `pyproject.toml` with console script entry point (`taskflow`)

## Project Structure (intended)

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

## Commands

| Purpose | Command |
|---------|---------|
| Install deps (dev) | `pip install -e ".[dev]"` |
| Run tests | `pytest` |
| Run tests with coverage | `pytest --cov=taskflow --cov-report=term-missing` |
| Type check | `mypy taskflow` |
| Lint | `ruff check taskflow tests` |
| Format | `ruff format taskflow tests` |
| Run CLI | `python -m taskflow.cli` or `taskflow` after install |

## Coding Conventions

- Python 3.10+ type hints on all public functions and methods.
- Dataclasses for models (`models.py`).
- Repository pattern for DB access (`repository.py`); keep SQL contained there.
- CLI layer (`cli.py`) handles input/output only; delegates business logic to the repository.
- Use `rich` for all terminal output (tables, colors, panels).
- No comments unless explaining non-obvious logic.
- Docstrings on public modules, classes, and functions.
- Max line length: 100 (ruff default).

## Verification Checklist

Before considering a change complete:

- [ ] `pytest` passes
- [ ] `mypy taskflow` passes (no type errors)
- [ ] `ruff check taskflow tests` passes (no lint errors)
- [ ] `ruff format --check taskflow tests` passes (properly formatted)
- [ ] New features have corresponding unit tests
- [ ] Coverage stays >= 80%

## Notes

- The codebase is not yet implemented; only `PROJECT.md` and `README.md` exist.
- Follow existing patterns once code is added; match naming and style of neighboring files.
- Do not commit secrets or keys.
- Do not push — pushing happens automatically on turn completion.
