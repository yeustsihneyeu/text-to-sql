from src.prompts.prompt import Prompt
import json

from src.answer_generation.classes import AnswerGenerationInput


answer_generation_prompt = Prompt(
    model_type="ollama",
    model_name="",
    version="1",
    variables={
        "query": "",
        "selected_tables": "",
        "table_schemas": "",
        "sql": "",
        "sql_result": "",
    },
    prompt_text="""
You are generating the final natural-language answer for a text-to-SQL system.

User question:
{query}

Selected tables:
{selected_tables}

Available schema:
{table_schemas}

Executed SQL:
{sql}

SQL result:
{sql_result}

Task:
- Answer the user question using the SQL result as the source of truth.
- Write a concise, direct, user-facing answer in natural language.
- If the result is tabular, summarize the most relevant values instead of dumping raw rows unless the question explicitly asks for a list.
- If the result contains a single value, state it clearly with the correct business meaning.
- If the result is empty, say that no matching data was found.

Rules:
- Do not mention SQL, tables, schema, or database internals unless the user explicitly asked for them.
- Do not invent values that are not present in the SQL result.
- Preserve units, ranking, ordering, and time references implied by the question or visible in the result.
- Keep the answer short, factual, and readable.
- Return only the final answer text.
    """
)

def format_sql_result(sql_result: dict | None) -> str:
    if sql_result is None:
        return "status: unavailable\nreason: the question cannot be answered from the database"

    columns = sql_result.get("columns", [])
    rows = sql_result.get("rows", [])
    row_count = sql_result.get("row_count", 0)
    payload = {
        "columns": columns,
        "row_count": row_count,
        "rows": rows,
    }
    return json.dumps(payload, ensure_ascii=True, indent=2)


def build_answer_prompt_vars(input: AnswerGenerationInput) -> dict[str, str]:
    return {
        "query": input.query,
        "selected_tables": ", ".join(input.selected_tables) or "Unknown",
        "table_schemas": input.table_schemas,
        "sql": input.sql,
        "sql_result": format_sql_result(input.sql_result),
    }
