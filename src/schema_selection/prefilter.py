import json
import re
from dataclasses import dataclass
from pathlib import Path


STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "by",
    "for",
    "from",
    "in",
    "is",
    "me",
    "of",
    "on",
    "or",
    "show",
    "the",
    "to",
    "what",
    "which",
    "with",
}


@dataclass(slots=True)
class TableCandidate:
    table: str
    description: str
    columns: list[str]
    foreign_keys: list[dict]
    score: int
    matched_terms: list[str]


def tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9_]+", text.lower())
    normalized = set(tokens)
    normalized.update(token[:-1] for token in tokens if token.endswith("s") and len(token) > 3)
    return [token for token in normalized if token and token not in STOPWORDS]


def load_schema(schema_path: Path) -> list[dict]:
    return [json.loads(line) for line in schema_path.read_text().splitlines() if line.strip()]


def score_table(query_terms: list[str], record: dict) -> TableCandidate:
    table_name = record["table"]
    description = record.get("description", "")
    column_names = [column["name"] for column in record.get("columns", [])]
    foreign_keys = record.get("foreign_keys", [])

    table_terms = set(tokenize(table_name.replace("_", " ")))
    description_terms = set(tokenize(description))
    column_terms = set()
    for column_name in column_names:
        column_terms.update(tokenize(column_name.replace("_", " ")))

    matched_terms: list[str] = []
    score = 0

    for term in query_terms:
        term_score = 0

        if term in table_terms:
            term_score += 5
        if term in column_terms:
            term_score += 3
        if term in description_terms:
            term_score += 2

        if term_score:
            matched_terms.append(term)
            score += term_score

    return TableCandidate(
        table=table_name,
        description=description,
        columns=column_names,
        foreign_keys=foreign_keys,
        score=score,
        matched_terms=sorted(set(matched_terms)),
    )


@dataclass(slots=True)
class SchemaPrefilter:
    schema_records: list[dict]

    @classmethod
    def from_path(cls, schema_path: Path) -> "SchemaPrefilter":
        return cls(schema_records=load_schema(schema_path))

    def rank(self, query: str, top_k: int = 5) -> list[TableCandidate]:
        query_terms = tokenize(query)
        ranked = [score_table(query_terms, record) for record in self.schema_records]
        ranked.sort(key=lambda item: (-item.score, item.table))
        return [candidate for candidate in ranked if candidate.score > 0][:top_k]


def prefilter_tables(query: str, schema_path: Path, top_k: int = 5) -> list[TableCandidate]:
    return SchemaPrefilter.from_path(schema_path).rank(query=query, top_k=top_k)


def format_candidates(candidates: list[TableCandidate]) -> list[str]:
    formatted_blocks: list[str] = []

    for candidate in candidates:
        foreign_keys = (
            ", ".join(
                f"{fk['from_column']} -> {fk['referenced_table']}.{fk['referenced_column']}"
                for fk in candidate.foreign_keys
            )
            if candidate.foreign_keys
            else "None"
        )

        matched_terms = ", ".join(candidate.matched_terms) if candidate.matched_terms else "None"

        formatted_blocks.append(
            "\n".join(
                [
                    f"Table: {candidate.table}",
                    f"Description: {candidate.description}",
                    f"Columns: {', '.join(candidate.columns)}",
                    f"Foreign keys: {foreign_keys}",
                    f"Matched terms: {matched_terms}",
                    f"Score: {candidate.score}",
                ]
            )
        )

    return formatted_blocks
