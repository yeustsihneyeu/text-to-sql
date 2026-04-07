from pydantic import BaseModel
from dataclasses import dataclass
from src.schema_selection.prefilter import TableCandidate
from typing import Any


@dataclass(slots=True)
class SqlGenerationInput():
    query: str
    selected_tables: list[str]
    reasoning: str
    join_hints: list[str]
    table_schemas: list[TableCandidate]


class SqlGenerationOutput(BaseModel):
    sql: str
    reasoning: str


@dataclass(slots=True)
class ValidationCheck:
    ok: bool
    error: str | None = None
    details: dict[str, Any] | None = None


@dataclass
class ValidationOutput:
    sql: str
    syntax_valid: bool
    guardrail_valid: bool
    error: str | None 