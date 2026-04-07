from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class ExecutionResult:
    executable: bool
    error: str | None
    columns: list[str] | None
    row_count: int | None
    rows: list[tuple[Any, ...]] | None
