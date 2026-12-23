"""Shared test fixtures."""

import tempfile
from pathlib import Path

import pytest


@pytest.fixture
def tmp_db_path() -> Path:
    """Provide a temporary database path for isolated tests."""
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        path = Path(f.name)
    yield path
    path.unlink(missing_ok=True)
