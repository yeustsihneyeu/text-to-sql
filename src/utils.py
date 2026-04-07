from pathlib import Path

from src.schema_selection.classes import SchemaSelectionOutput
from src.schema_selection.prefilter import TableCandidate, load_schema, score_table, tokenize
from src.sql_generation.classes import SqlGenerationInput


def select_table_schemas(
    query: str,
    selected_tables: list[str],
    candidates: list[TableCandidate],
) -> list[TableCandidate]:
    selected_table_names = set(selected_tables)
    ranked_candidates_by_table = {candidate.table: candidate for candidate in candidates}
    query_terms = tokenize(query)
    table_schemas: list[TableCandidate] = []

    for table_name in selected_tables:
        if table_name in ranked_candidates_by_table:
            table_schemas.append(ranked_candidates_by_table[table_name])
            continue

        # Fill missing selected tables from schema metadata even if they were not in the candidate pool.
        table_schemas.append(
            TableCandidate(
                table=table_name,
                description="",
                columns=[],
                foreign_keys=[],
                score=0,
                matched_terms=[],
            )
        )

    return [candidate for candidate in table_schemas if candidate.table in selected_table_names]


def load_selected_table_schemas(
    query: str,
    selected_tables: list[str],
    schema_path: Path,
) -> list[TableCandidate]:
    schema_records = load_schema(schema_path)
    records_by_table = {record["table"]: record for record in schema_records}
    query_terms = tokenize(query)
    table_schemas: list[TableCandidate] = []

    for table_name in selected_tables:
        if table_name not in records_by_table:
            raise ValueError(f"Unknown table in selected_tables: {table_name}")

        table_schemas.append(score_table(query_terms, records_by_table[table_name]))

    return table_schemas


def build_sql_generation_input(
    query: str,
    selected_tables: list[str],
    table_schemas: list[TableCandidate],
    reasoning: str = "",
    join_hints: list[str] | None = None,
) -> SqlGenerationInput:
    return SqlGenerationInput(
        query=query,
        selected_tables=selected_tables,
        reasoning=reasoning,
        join_hints=join_hints or [],
        table_schemas=table_schemas,
    )


def build_sql_generation_input_from_tables(
    query: str,
    selected_tables: list[str],
    schema_path: Path,
    reasoning: str = "",
    join_hints: list[str] | None = None,
) -> SqlGenerationInput:
    table_schemas = load_selected_table_schemas(
        query=query,
        selected_tables=selected_tables,
        schema_path=schema_path,
    )
    return build_sql_generation_input(
        query=query,
        selected_tables=selected_tables,
        table_schemas=table_schemas,
        reasoning=reasoning,
        join_hints=join_hints,
    )


def build_sql_generation_input_from_schema_selection(
    query: str,
    result: SchemaSelectionOutput,
    candidates: list[TableCandidate] | None = None,
    schema_path: Path | None = None,
) -> SqlGenerationInput:
    if candidates is None and schema_path is None:
        raise ValueError("Either candidates or schema_path must be provided")

    if candidates is not None:
        table_schemas = select_table_schemas(
            query=query,
            selected_tables=result.selected_tables,
            candidates=candidates,
        )
    else:
        table_schemas = load_selected_table_schemas(
            query=query,
            selected_tables=result.selected_tables,
            schema_path=schema_path,
        )

    return build_sql_generation_input(
        query=query,
        selected_tables=result.selected_tables,
        table_schemas=table_schemas,
        reasoning=result.reasoning,
        join_hints=result.join_hints,
    )
