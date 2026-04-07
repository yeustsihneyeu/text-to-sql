from dataclasses import dataclass


@dataclass(slots=True)
class AnswerGenerationInput():
    query: str
    selected_tables: list[str]
    sql: str
    sql_result: dict | None
    table_schemas: str = "Not provided."
