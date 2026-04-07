from pydantic import BaseModel


class SchemaSelectionOutput(BaseModel):
    selected_tables: list[str]
    reasoning: str
    join_hints: list[str]
