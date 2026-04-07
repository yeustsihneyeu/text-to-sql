"""SQL execution stage."""

from .classes import ExecutionResult
from .executor import SQLiteExecutor

__all__ = [
    "ExecutionResult",
    "SQLiteExecutor",
]
