"""Task model definitions."""

from dataclasses import dataclass


@dataclass
class Task:
    """A single task."""

    id: int | None
    description: str
    status: str
    created_at: str | None = None
    completed_at: str | None = None

    @property
    def is_completed(self) -> bool:
        """Return True if the task is completed."""
        return self.status == "completed"
