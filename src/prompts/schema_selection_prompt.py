from src.schema_selection import TableCandidate, format_candidates
from src.schema_selection.classes import SchemaSelectionOutput
from src.prompts.prompt import Prompt

schema_selection_prompt = Prompt(
    model_type="ollama",
    model_name="",
    version="1",
    variables={"query": "", "formatted_candidates": ""},
    output_model=SchemaSelectionOutput,
    prompt_text="""
You are selecting the minimal relevant database schema for a text-to-SQL task.

User question:
{query}

Candidate tables:
{formatted_candidates}

Task:
- Select only the tables that are necessary to answer the user question.
- Prefer the smallest sufficient subset of tables.
- Use foreign keys and shared business entities to infer likely joins.
- Exclude tables that are only loosely related.

Rules:
- Provide concise reasoning for the selected tables.
- Suggest join conditions only when they are relevant and supported by the schema context.
- Do not include SQL.
- Do not include tables unless they are needed for the question.
""",
)


def build_schema_selection_prompt(query: str, candidates: list[TableCandidate]) -> str:
    formatted_candidates = "\n\n".join(format_candidates(candidates))

    return f"""
You are selecting the minimal relevant database schema for a text-to-SQL task.

User question:
{query}

Candidate tables:
{formatted_candidates}

Task:
- Select only the tables that are necessary to answer the user question.
- Prefer the smallest sufficient subset of tables.
- Use foreign keys and shared business entities to infer likely joins.
- Exclude tables that are only loosely related.

Rules:
- Provide concise reasoning for the selected tables.
- Suggest join conditions only when they are relevant and supported by the schema context.
- Do not include SQL.
- Do not include tables unless they are needed for the question.
"""
