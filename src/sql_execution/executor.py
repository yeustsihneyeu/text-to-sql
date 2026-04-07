import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from src.sql_execution.classes import ExecutionResult


@dataclass(slots=True)
class SQLiteExecutor:
    db_path: Path = Path("data/olist.sqlite")
    fetch_limit: int = 10_000

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    @staticmethod
    def _normalize_value(value: Any) -> Any:
        if isinstance(value, float):
            return round(value, 8)
        return value

    def execute(self, sql: str) -> ExecutionResult:
        try:
            with self._connect() as connection:
                cursor = connection.execute(sql)
                rows = cursor.fetchmany(self.fetch_limit)
                columns = [item[0] for item in cursor.description] if cursor.description else []
        except sqlite3.Error as exc:
            return ExecutionResult(False, str(exc), None, None, None)

        normalized_rows = [
            tuple(self._normalize_value(value) for value in row)
            for row in rows
        ]

        return ExecutionResult(
            executable=True,
            error=None,
            columns=columns,
            row_count=len(normalized_rows),
            rows=normalized_rows,
        )
