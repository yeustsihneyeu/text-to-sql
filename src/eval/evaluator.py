import json
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import sqlglot
from sqlglot.errors import ParseError

from src.models import StructuredGenerationOutput
from src.pipelines.pipeline import PipelineTrace
from src.schema_selection import SchemaSelectionOutput
from src.sql_execution import ExecutionResult, SQLiteExecutor


@dataclass(slots=True)
class SchemaSelectionTest:
    query: str
    expected_tables: list[str]


class SchemaSelectionEvaluator:
    
    @classmethod
    def load_test(cls, dataset_path: Path) -> list[SchemaSelectionTest]:
        rows: list[SchemaSelectionTest] = []

        for line in Path(dataset_path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            payload = json.loads(line)
            rows.append(
                SchemaSelectionTest(
                    query=payload.get("query", payload["question"]),
                    expected_tables=payload["expected_tables"],
                )
            )

        return rows

    def precision(self, expected_tables: list[str], predicted_tables: list[str]) -> float:
        expected = set(expected_tables)
        predicted = set(predicted_tables)

        if not predicted:
            return 0.0

        return len(expected & predicted) / len(predicted)

    def recall(self, expected_tables: list[str], predicted_tables: list[str]) -> float:
        expected = set(expected_tables)
        predicted = set(predicted_tables)

        if not expected:
            return 0.0

        return len(expected & predicted) / len(expected)

    def f1(self, expected_tables: list[str], predicted_tables: list[str]) -> float:
        precision = self.precision(expected_tables, predicted_tables)
        recall = self.recall(expected_tables, predicted_tables)

        if precision + recall == 0:
            return 0.0

        return 2 * precision * recall / (precision + recall)

    def evaluate_example(
        self,
        expected_tables: list[str],
        prediction: StructuredGenerationOutput[SchemaSelectionOutput],
    ) -> dict[str, Any]:
        predicted_tables = prediction.result.selected_tables if prediction.result else []

        return {
            "expected_tables": expected_tables,
            "predicted_tables": predicted_tables,
            "precision": self.precision(expected_tables, predicted_tables),
            "recall": self.recall(expected_tables, predicted_tables),
            "f1": self.f1(expected_tables, predicted_tables),
            "exact_match": set(expected_tables) == set(predicted_tables),
            "valid_json": prediction.valid_json,
            "raw_response": prediction.raw_response,
        }

    def evaluate(
        self,
        dataset: list[SchemaSelectionTest],
        predictions: list[StructuredGenerationOutput[SchemaSelectionOutput]],
    ) -> dict[str, Any]:
        if len(dataset) != len(predictions):
            raise ValueError("dataset and predictions must have the same length")

        rows = []
        for item, prediction in zip(dataset, predictions, strict=True):
            result = self.evaluate_example(item.expected_tables, prediction)
            result["query"] = item.query
            rows.append(result)

        total = len(rows)

        return {
            "count": total,
            "avg_precision": sum(row["precision"] for row in rows) / total if total else 0.0,
            "avg_recall": sum(row["recall"] for row in rows) / total if total else 0.0,
            "avg_f1": sum(row["f1"] for row in rows) / total if total else 0.0,
            "exact_match_accuracy": sum(row["exact_match"] for row in rows) / total if total else 0.0,
            "json_validity_rate": sum(row["valid_json"] for row in rows) / total if total else 0.0,
            "rows": rows,
        }


@dataclass(slots=True)
class ParseRateOutput:
    valid: bool
    error: str | None
    normalized_sql: str | None


@dataclass(slots=True)
class ResultSetAccuracyOutput:
    correct: bool
    score: float
    error: str | None
    gold_row_count: int | None
    predicted_row_count: int | None


@dataclass(slots=True)
class SqlExample:
    id: str
    question: str
    expected_tables: list[str]
    gold_sql: str
    tags: list[str]
    difficulty: str
    explanation: str


@dataclass(slots=True)
class SqlEvaluator:
    db_path: Path = Path(__file__).resolve().parents[2] / "data" / "olist.sqlite"
    fetch_limit: int = 10_000

    @classmethod
    def load_test(cls, dataset_path: Path) -> list[SqlExample]:
        rows: list[SqlExample] = []

        for line in Path(dataset_path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            payload = json.loads(line)
            rows.append(
                SqlExample(
                    id=payload["id"],
                    question=payload["question"],
                    expected_tables=payload["expected_tables"],
                    gold_sql=payload["gold_sql"],
                    tags=payload["tags"],
                    difficulty=payload["difficulty"],
                    explanation=payload["explanation"],
                )
            )

        return rows

    def _normalize_special_sql(self, sql: str) -> str:
        return sql.strip()

    def _parse_rate(self, sql: str, dialect: str) -> ParseRateOutput:
        normalized = self._normalize_special_sql(sql)

        if normalized.lower() == "cannot_answer":
            return ParseRateOutput(True, None, normalized.lower())

        try:
            parsed = sqlglot.parse_one(normalized, dialect=dialect)
            return ParseRateOutput(True, None, parsed.sql(dialect=dialect))
        except ParseError as exc:
            return ParseRateOutput(False, str(exc), None)

    def _executor(self) -> SQLiteExecutor:
        return SQLiteExecutor(db_path=self.db_path, fetch_limit=self.fetch_limit)

    def _execute_sql(self, sql: str) -> ExecutionResult:
        normalized = self._normalize_special_sql(sql)

        if normalized.lower() == "cannot_answer":
            return ExecutionResult(True, None, None, None, None)

        return self._executor().execute(normalized)

    def _execution_rate(self, sql: str, dialect: str) -> ExecutionResult:
        parse_result = self._parse_rate(sql=sql, dialect=dialect)
        if not parse_result.valid:
            return ExecutionResult(False, parse_result.error, None, None, None)

        return self._execute_sql(sql)

    def _canonicalize_rows(self, rows: list[tuple[Any, ...]] | None) -> list[tuple[Any, ...]] | None:
        if rows is None:
            return None

        return sorted(rows, key=repr)

    def _result_set_accuracy(
        self,
        gold_sql: str,
        predicted_sql: str,
        dialect: str,
    ) -> ResultSetAccuracyOutput:
        gold_normalized = self._normalize_special_sql(gold_sql).lower()
        predicted_normalized = self._normalize_special_sql(predicted_sql).lower()

        if gold_normalized == "cannot_answer" or predicted_normalized == "cannot_answer":
            correct = gold_normalized == predicted_normalized
            return ResultSetAccuracyOutput(
                correct=correct,
                score=1.0 if correct else 0.0,
                error=None,
                gold_row_count=None,
                predicted_row_count=None,
            )

        gold_execution = self._execution_rate(sql=gold_sql, dialect=dialect)
        if not gold_execution.executable:
            return ResultSetAccuracyOutput(
                correct=False,
                score=0.0,
                error=f"gold_sql failed: {gold_execution.error}",
                gold_row_count=None,
                predicted_row_count=None,
            )

        predicted_execution = self._execution_rate(sql=predicted_sql, dialect=dialect)
        if not predicted_execution.executable:
            return ResultSetAccuracyOutput(
                correct=False,
                score=0.0,
                error=f"predicted_sql failed: {predicted_execution.error}",
                gold_row_count=gold_execution.row_count,
                predicted_row_count=None,
            )

        gold_rows = self._canonicalize_rows(gold_execution.rows)
        predicted_rows = self._canonicalize_rows(predicted_execution.rows)
        correct = gold_rows == predicted_rows

        return ResultSetAccuracyOutput(
            correct=correct,
            score=1.0 if correct else 0.0,
            error=None,
            gold_row_count=gold_execution.row_count,
            predicted_row_count=predicted_execution.row_count,
        )

    def evaluate_sql(self, sql: str, dialect: str = "sqlite") -> dict[str, Any]:
        parse_result = self._parse_rate(sql=sql, dialect=dialect)
        execution_result = self._execution_rate(sql=sql, dialect=dialect)

        return {
            "sql": sql,
            "dialect": dialect,
            "parse_valid": parse_result.valid,
            "parse_error": parse_result.error,
            "normalized_sql": parse_result.normalized_sql,
            "execution_valid": execution_result.executable,
            "execution_error": execution_result.error,
            "columns": execution_result.columns,
            "row_count": execution_result.row_count,
        }

    def evaluate_example(
        self,
        gold_sql: str,
        predicted_sql: str,
        generation_latency_seconds: float | None = None,
        dialect: str = "sqlite",
    ) -> dict[str, Any]:
        parse_result = self._parse_rate(sql=predicted_sql, dialect=dialect)
        execution_result = self._execution_rate(sql=predicted_sql, dialect=dialect)
        result_accuracy = self._result_set_accuracy(
            gold_sql=gold_sql,
            predicted_sql=predicted_sql,
            dialect=dialect,
        )

        return {
            "gold_sql": gold_sql,
            "predicted_sql": predicted_sql,
            "parse_valid": parse_result.valid,
            "parse_error": parse_result.error,
            "normalized_sql": parse_result.normalized_sql,
            "execution_valid": execution_result.executable,
            "execution_error": execution_result.error,
            "result_set_match": result_accuracy.correct,
            "result_set_accuracy": result_accuracy.score,
            "result_set_error": result_accuracy.error,
            "gold_row_count": result_accuracy.gold_row_count,
            "predicted_row_count": result_accuracy.predicted_row_count,
            "generation_latency_seconds": generation_latency_seconds,
        }

    def evaluate(
        self,
        dataset: list[SqlExample],
        predictions: list[str],
        generation_latencies_seconds: list[float | None] | None = None,
        dialect: str = "sqlite",
    ) -> dict[str, Any]:
        if len(dataset) != len(predictions):
            raise ValueError("dataset and predictions must have the same length")
        if generation_latencies_seconds is not None and len(dataset) != len(generation_latencies_seconds):
            raise ValueError("dataset and generation_latencies_seconds must have the same length")

        rows = []
        latencies = generation_latencies_seconds or [None] * len(dataset)
        for item, prediction, latency in zip(dataset, predictions, latencies, strict=True):
            result = self.evaluate_example(
                gold_sql=item.gold_sql,
                predicted_sql=prediction,
                generation_latency_seconds=latency,
                dialect=dialect,
            )
            result["id"] = item.id
            result["question"] = item.question
            result["difficulty"] = item.difficulty
            result["tags"] = item.tags
            rows.append(result)

        total = len(rows)
        difficulty_counts = Counter(item.difficulty for item in dataset)
        latency_rows = [
            row["generation_latency_seconds"]
            for row in rows
            if row["generation_latency_seconds"] is not None
        ]

        return {
            "count": total,
            "difficulty_counts": dict(difficulty_counts),
            "parse_rate": sum(row["parse_valid"] for row in rows) / total if total else 0.0,
            "execution_rate": sum(row["execution_valid"] for row in rows) / total if total else 0.0,
            "result_set_accuracy": sum(row["result_set_accuracy"] for row in rows) / total if total else 0.0,
            "avg_generation_latency_seconds": (
                sum(latency_rows) / len(latency_rows) if latency_rows else None
            ),
            "rows": rows,
        }


@dataclass(slots=True)
class AnswerExample:
    id: str
    question: str
    gold_sql: str
    gold_result: dict[str, Any] | None
    tags: list[str]
    difficulty: str


@dataclass(slots=True)
class AnswerEvaluator:
    negative_markers: tuple[str, ...] = (
        "cannot answer",
        "can't answer",
        "not enough data",
        "not available",
        "no data",
        "unknown",
        "cannot be answered",
    )
    empty_result_markers: tuple[str, ...] = (
        "no data",
        "no matching",
        "not found",
        "none",
        "zero",
        "0",
    )
    max_rows_to_check: int = 3
    max_values_per_row: int = 3

    @classmethod
    def load_test(cls, dataset_path: Path) -> list[AnswerExample]:
        rows: list[AnswerExample] = []

        for line in Path(dataset_path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            payload = json.loads(line)
            rows.append(
                AnswerExample(
                    id=payload["id"],
                    question=payload["question"],
                    gold_sql=payload["gold_sql"],
                    gold_result=payload.get("gold_result"),
                    tags=payload["tags"],
                    difficulty=payload["difficulty"],
                )
            )

        return rows

    def _normalize_text(self, text: str) -> str:
        normalized = text.lower().strip()
        normalized = normalized.replace(",", "")
        normalized = re.sub(r"\s+", " ", normalized)
        return normalized

    def _candidate_value_strings(self, value: Any) -> set[str]:
        if value is None:
            return {"null", "none", "missing"}

        if isinstance(value, bool):
            return {str(value).lower()}

        if isinstance(value, int):
            return {str(value), f"{value:,}", f"{value:,}".replace(",", "")}

        if isinstance(value, float):
            rounded_int = int(round(value))
            return {
                str(value),
                f"{value:.1f}",
                f"{value:.2f}",
                f"{value:.3f}",
                str(rounded_int),
            }

        normalized = self._normalize_text(str(value))
        return {normalized}

    def _row_match_score(self, row: list[Any], normalized_answer: str) -> float:
        values = row[: self.max_values_per_row]
        if not values:
            return 0.0

        matched = 0
        for value in values:
            candidates = self._candidate_value_strings(value)
            if any(candidate and candidate in normalized_answer for candidate in candidates):
                matched += 1

        return matched / len(values)

    def _extract_expected_tokens(self, gold_result: dict[str, Any]) -> set[str]:
        rows = gold_result.get("rows", []) or []
        expected_tokens: set[str] = set()

        for row in rows[: self.max_rows_to_check]:
            for value in row[: self.max_values_per_row]:
                expected_tokens.update(self._candidate_value_strings(value))

        return {token for token in expected_tokens if token}

    def faithfulness_deterministic(
        self,
        answer: str,
        gold_result: dict[str, Any] | None,
    ) -> dict[str, Any]:
        normalized_answer = self._normalize_text(answer)

        if gold_result is None:
            matched = any(marker in normalized_answer for marker in self.negative_markers)
            return {
                "faithful": matched,
                "score": 1.0 if matched else 0.0,
                "matched_tokens": [],
                "expected_tokens": [],
                "error": None if matched else "Answer should indicate that the question cannot be answered from the data.",
            }

        row_count = gold_result.get("row_count", 0) or 0
        rows = gold_result.get("rows", []) or []

        if row_count == 0 or not rows:
            matched = any(marker in normalized_answer for marker in self.empty_result_markers)
            return {
                "faithful": matched,
                "score": 1.0 if matched else 0.0,
                "matched_tokens": [],
                "expected_tokens": [],
                "error": None if matched else "Answer should indicate that the result is empty.",
            }

        expected_tokens = sorted(self._extract_expected_tokens(gold_result))
        matched_tokens = [token for token in expected_tokens if token in normalized_answer]
        token_coverage = len(matched_tokens) / len(expected_tokens) if expected_tokens else 0.0
        row_scores = [self._row_match_score(row, normalized_answer) for row in rows[: self.max_rows_to_check]]
        best_row_score = max(row_scores, default=0.0)

        if row_count == 1 and len(rows[0]) == 1:
            faithful = best_row_score >= 1.0
            score = best_row_score
        else:
            faithful = best_row_score >= 0.5 or token_coverage >= 0.3
            score = max(best_row_score, token_coverage)

        return {
            "faithful": faithful,
            "score": score,
            "matched_tokens": matched_tokens,
            "expected_tokens": expected_tokens,
            "error": None if faithful else "Answer does not mention enough values supported by the gold result.",
        }

    def faithfulness_llm_as_judge(self) -> None:
        raise NotImplementedError("LLM-as-judge evaluation is not implemented yet.")

    def evaluate_example(
        self,
        item: AnswerExample,
        predicted_answer: str,
        generation_latency_seconds: float | None = None,
    ) -> dict[str, Any]:
        faithfulness = self.faithfulness_deterministic(
            answer=predicted_answer,
            gold_result=item.gold_result,
        )

        return {
            "id": item.id,
            "question": item.question,
            "gold_sql": item.gold_sql,
            "gold_result": item.gold_result,
            "predicted_answer": predicted_answer,
            "faithful": faithfulness["faithful"],
            "faithfulness_score": faithfulness["score"],
            "faithfulness_error": faithfulness["error"],
            "matched_tokens": faithfulness["matched_tokens"],
            "expected_tokens": faithfulness["expected_tokens"],
            "generation_latency_seconds": generation_latency_seconds,
            "difficulty": item.difficulty,
            "tags": item.tags,
        }

    def evaluate(
        self,
        dataset: list[AnswerExample],
        predictions: list[str],
        generation_latencies_seconds: list[float | None] | None = None,
    ) -> dict[str, Any]:
        if len(dataset) != len(predictions):
            raise ValueError("dataset and predictions must have the same length")
        if generation_latencies_seconds is not None and len(dataset) != len(generation_latencies_seconds):
            raise ValueError("dataset and generation_latencies_seconds must have the same length")

        rows = []
        latencies = generation_latencies_seconds or [None] * len(dataset)
        for item, prediction, latency in zip(dataset, predictions, latencies, strict=True):
            rows.append(
                self.evaluate_example(
                    item=item,
                    predicted_answer=prediction,
                    generation_latency_seconds=latency,
                )
            )

        total = len(rows)
        difficulty_counts = Counter(item.difficulty for item in dataset)
        latency_rows = [
            row["generation_latency_seconds"]
            for row in rows
            if row["generation_latency_seconds"] is not None
        ]

        return {
            "count": total,
            "difficulty_counts": dict(difficulty_counts),
            "faithfulness_rate": sum(row["faithful"] for row in rows) / total if total else 0.0,
            "avg_faithfulness_score": (
                sum(row["faithfulness_score"] for row in rows) / total if total else 0.0
            ),
            "avg_generation_latency_seconds": (
                sum(latency_rows) / len(latency_rows) if latency_rows else None
            ),
            "rows": rows,
        }


@dataclass(slots=True)
class PipelineExample:
    id: str
    question: str
    expected_tables: list[str]
    gold_sql: str
    gold_result: dict[str, Any] | None
    tags: list[str]
    difficulty: str
    explanation: str


@dataclass(slots=True)
class PipelineEvaluator:
    answer_evaluator: AnswerEvaluator = field(default_factory=AnswerEvaluator)

    @classmethod
    def load_test(cls, dataset_path: Path) -> list[PipelineExample]:
        rows: list[PipelineExample] = []

        for line in Path(dataset_path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            payload = json.loads(line)
            rows.append(
                PipelineExample(
                    id=payload["id"],
                    question=payload["question"],
                    expected_tables=payload["expected_tables"],
                    gold_sql=payload["gold_sql"],
                    gold_result=payload.get("gold_result"),
                    tags=payload["tags"],
                    difficulty=payload["difficulty"],
                    explanation=payload["explanation"],
                )
            )

        return rows

    @staticmethod
    def _canonicalize_rows(rows: list[list[Any]] | None) -> list[tuple[Any, ...]] | None:
        if rows is None:
            return None
        return sorted((tuple(row) for row in rows), key=repr)

    def _result_set_match(
        self,
        gold_result: dict[str, Any] | None,
        predicted_result: dict[str, Any] | None,
    ) -> bool:
        if gold_result is None or predicted_result is None:
            return gold_result is None and predicted_result is None

        gold_rows = self._canonicalize_rows(gold_result.get("rows"))
        predicted_rows = self._canonicalize_rows(predicted_result.get("rows"))
        return gold_rows == predicted_rows

    def evaluate_example(
        self,
        item: PipelineExample,
        trace: PipelineTrace,
    ) -> dict[str, Any]:
        sql_result_match = self._result_set_match(item.gold_result, trace.sql_result)
        cannot_answer_match = (item.gold_sql.strip().lower() == "cannot_answer") == (
            (trace.sql_output.sql.strip().lower() == "cannot_answer")
            if trace.sql_output is not None
            else False
        )
        answer_eval = self.answer_evaluator.evaluate_example(
            AnswerExample(
                id=item.id,
                question=item.question,
                gold_sql=item.gold_sql,
                gold_result=item.gold_result,
                tags=item.tags,
                difficulty=item.difficulty,
            ),
            predicted_answer=trace.answer or "",
        )

        return {
            "id": item.id,
            "question": item.question,
            "difficulty": item.difficulty,
            "tags": item.tags,
            "status": trace.status,
            "error_stage": trace.error_stage,
            "error_message": trace.error_message,
            "completed": trace.status == "completed",
            "selected_tables": (
                trace.schema_selection.selected_tables
                if trace.schema_selection is not None
                else None
            ),
            "predicted_sql": trace.sql_output.sql if trace.sql_output is not None else None,
            "gold_sql": item.gold_sql,
            "gold_result": item.gold_result,
            "predicted_result": trace.sql_result,
            "sql_result_match": sql_result_match,
            "cannot_answer_match": cannot_answer_match,
            "predicted_answer": trace.answer,
            "answer_faithful": answer_eval["faithful"],
            "answer_faithfulness_score": answer_eval["faithfulness_score"],
            "answer_faithfulness_error": answer_eval["faithfulness_error"],
        }

    def evaluate(
        self,
        dataset: list[PipelineExample],
        traces: list[PipelineTrace],
    ) -> dict[str, Any]:
        if len(dataset) != len(traces):
            raise ValueError("dataset and traces must have the same length")

        rows = [
            self.evaluate_example(item, trace)
            for item, trace in zip(dataset, traces, strict=True)
        ]

        total = len(rows)
        difficulty_counts = Counter(item.difficulty for item in dataset)
        status_counts = Counter(row["status"] for row in rows)
        error_stage_counts = Counter(
            row["error_stage"] for row in rows if row["error_stage"] is not None
        )

        return {
            "count": total,
            "difficulty_counts": dict(difficulty_counts),
            "status_counts": dict(status_counts),
            "error_stage_counts": dict(error_stage_counts),
            "pipeline_success_rate": sum(row["completed"] for row in rows) / total if total else 0.0,
            "sql_result_accuracy": sum(row["sql_result_match"] for row in rows) / total if total else 0.0,
            "answer_faithfulness_rate": sum(row["answer_faithful"] for row in rows) / total if total else 0.0,
            "avg_answer_faithfulness_score": (
                sum(row["answer_faithfulness_score"] for row in rows) / total if total else 0.0
            ),
            "cannot_answer_accuracy": (
                sum(row["cannot_answer_match"] for row in rows) / total if total else 0.0
            ),
            "rows": rows,
        }
