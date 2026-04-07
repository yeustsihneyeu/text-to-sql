import json

from src.prompts.prompt import Prompt
from src.sql_generation.classes import SqlGenerationOutput
from src.sql_generation.classes import SqlGenerationInput


sql_generation_prompt = Prompt(
    model_type="ollama",
    model_name="",
    version="2",
    variables={
        "query": "",
        "selected_tables": "",
        "reasoning": "",
        "join_hints": "",
        "table_schemas": "",
    },
    output_model=SqlGenerationOutput,
    prompt_text="""
You are generating a read-only SQL query for a text-to-SQL task.

User question:
{query}

Selected tables:
{selected_tables}

Schema-selection reasoning:
{reasoning}

Join hints:
{join_hints}

Available schema:
{table_schemas}

Task:
- Write a single SQL query that answers the user question.
- Use only the tables and columns shown in the available schema.
- Prefer the selected tables and follow the join hints when they are relevant.
- Generate a query compatible with SQLite.

Rules:
- Provide concise reasoning for the generated query.
- Return only read-only SQL.
- Use only SELECT statements.
- Do not use INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, REPLACE, TRUNCATE, ATTACH, DETACH, or PRAGMA.
- Do not reference tables or columns that are not present in the available schema.
- Treat ordering as part of the answer, not an optional formatting choice.
- If the question asks for top/best/highest/lowest/most/least/expensive/cheapest, add an ORDER BY on the relevant metric and add LIMIT when the question specifies a count.
- If the question asks to break down, rank, or summarize counts/averages by a dimension, default to ORDER BY the main aggregate in DESC order unless the question clearly implies chronological or alphabetical ordering.
- If results are grouped by a time bucket such as day, month, or year, order by that bucket in ascending order unless the question explicitly asks for reverse ranking.
""",
)


def to_sql_generation_prompt_vars(sql_generation_input: SqlGenerationInput) -> dict[str, str]:
    selected_tables = ", ".join(sql_generation_input.selected_tables) or "None"
    reasoning = sql_generation_input.reasoning or "None"
    join_hints = "\n".join(sql_generation_input.join_hints) or "None"
    table_schemas = json.dumps(
        [
            {
                "table": candidate.table,
                "description": candidate.description,
                "columns": candidate.columns,
                "foreign_keys": candidate.foreign_keys,
            }
            for candidate in sql_generation_input.table_schemas
        ],
        ensure_ascii=True,
        indent=2,
    )

    return {
        "query": sql_generation_input.query,
        "selected_tables": selected_tables,
        "reasoning": reasoning,
        "join_hints": join_hints,
        "table_schemas": table_schemas,
    }
        
