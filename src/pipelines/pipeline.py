import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.answer_generation.classes import AnswerGenerationInput
from src.answer_generation.generator import AnswerGenerator
from src.intent_detection import detect_intent, safety_check
from src.models.llm import LLMModel
from src.prompts.answer_generation_prompt import answer_generation_prompt
from src.prompts.schema_selection_prompt import schema_selection_prompt
from src.prompts.sql_generation_prompt import sql_generation_prompt
from src.schema_selection import SchemaPrefilter, TableCandidate
from src.schema_selection.selector import Selector
from src.sql_execution import ExecutionResult, SQLiteExecutor
from src.sql_generation.classes import SqlGenerationInput, SqlGenerationOutput, ValidationOutput
from src.sql_generation.generator import SqlGenerator
from src.sql_generation.validator import SqlValidator
from src.utils import build_sql_generation_input_from_schema_selection


@dataclass(slots=True)
class PipelineTrace:
    query: str
    status: str
    error_stage: str | None
    error_message: str | None
    intent_name: str
    safety: dict[str, Any]
    candidates: list[TableCandidate]
    schema_selection: Any | None
    schema_selection_raw: str | None
    schema_selection_valid_json: bool
    sql_input: SqlGenerationInput | None
    sql_output: SqlGenerationOutput | None
    sql_output_raw: str | None
    sql_output_valid_json: bool
    validation: ValidationOutput | None
    execution: ExecutionResult | None
    sql_result: dict[str, Any] | None
    answer: str | None


@dataclass(slots=True)
class PipelineResponse:
    query: str
    status: str
    answer: str | None
    sql: str | None
    selected_tables: list[str] | None
    error: str | None


@dataclass(slots=True)
class Pipeline:
    model: LLMModel
    model_schema_selection: LLMModel | None = None
    model_sql: LLMModel | None = None
    schema_path: Path = Path("data/schema/olist.jsonl")
    db_path: Path = Path("data/olist.sqlite")
    top_k: int = 8
    fetch_limit: int = 100
    prefilter: SchemaPrefilter = field(init=False)
    selector: Selector = field(init=False)
    sql_generator: SqlGenerator = field(init=False)
    validator: SqlValidator = field(init=False)
    executor: SQLiteExecutor = field(init=False)
    answer_generator: AnswerGenerator = field(init=False)

    def __post_init__(self) -> None:
        self.model_schema_selection = (
            self.model_schema_selection
            if self.model_schema_selection is not None
            else self.model
        )
        self.model_sql = self.model_sql if self.model_sql is not None else self.model

        self.prefilter = SchemaPrefilter.from_path(self.schema_path)
        self.selector = Selector(
            prefilter=self.prefilter,
            prompt=schema_selection_prompt,
            model=self.model_schema_selection,
        )
        self.sql_generator = SqlGenerator(model=self.model_sql, prompt=sql_generation_prompt)
        self.validator = SqlValidator()
        self.executor = SQLiteExecutor(db_path=self.db_path, fetch_limit=self.fetch_limit)
        self.answer_generator = AnswerGenerator(model=self.model, prompt=answer_generation_prompt)

    def _build_result(
        self,
        query: str,
        intent_name: str,
        safety: dict[str, Any],
        *,
        status: str,
        error_stage: str | None = None,
        error_message: str | None = None,
        candidates: list[TableCandidate] | None = None,
        schema_selection: Any | None = None,
        schema_selection_raw: str | None = None,
        schema_selection_valid_json: bool = False,
        sql_input: SqlGenerationInput | None = None,
        sql_output: SqlGenerationOutput | None = None,
        sql_output_raw: str | None = None,
        sql_output_valid_json: bool = False,
        validation: ValidationOutput | None = None,
        execution: ExecutionResult | None = None,
        sql_result: dict[str, Any] | None = None,
        answer: str | None = None,
    ) -> PipelineTrace:
        return PipelineTrace(
            query=query,
            status=status,
            error_stage=error_stage,
            error_message=error_message,
            intent_name=intent_name,
            safety=safety,
            candidates=candidates or [],
            schema_selection=schema_selection,
            schema_selection_raw=schema_selection_raw,
            schema_selection_valid_json=schema_selection_valid_json,
            sql_input=sql_input,
            sql_output=sql_output,
            sql_output_raw=sql_output_raw,
            sql_output_valid_json=sql_output_valid_json,
            validation=validation,
            execution=execution,
            sql_result=sql_result,
            answer=answer,
        )

    @staticmethod
    def _trace_to_response(trace: PipelineTrace) -> PipelineResponse:
        return PipelineResponse(
            query=trace.query,
            status=trace.status,
            answer=trace.answer,
            sql=trace.sql_output.sql if trace.sql_output is not None else None,
            selected_tables=(
                trace.schema_selection.selected_tables
                if trace.schema_selection is not None
                else None
            ),
            error=trace.error_message,
        )

    @staticmethod
    def _serialize_table_schemas(sql_input: SqlGenerationInput) -> str:
        return json.dumps(
            [
                {
                    "table": candidate.table,
                    "columns": candidate.columns,
                    "foreign_keys": candidate.foreign_keys,
                }
                for candidate in sql_input.table_schemas
            ],
            ensure_ascii=True,
            indent=2,
        )

    @staticmethod
    def _execution_to_sql_result(execution: ExecutionResult) -> dict[str, Any]:
        return {
            "columns": execution.columns,
            "row_count": execution.row_count,
            "rows": [list(row) for row in execution.rows] if execution.rows else [],
        }

    def run_with_trace(self, query: str, top_k: int | None = None) -> PipelineTrace:
        intent = detect_intent(query)
        safety = safety_check(intent)
        resolved_top_k = top_k or self.top_k

        if safety["status"] != "allowed":
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="blocked",
                error_stage="intent_detection",
                error_message=safety["reason"],
                answer=safety["reason"],
            )

        candidates = self.prefilter.rank(query=query, top_k=resolved_top_k)
        if not candidates:
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="schema_selection_failed",
                error_stage="schema_selection",
                error_message="I could not find relevant tables for this question.",
                candidates=[],
                answer="I could not find relevant tables for this question.",
            )

        schema_selection = self.selector.schema_selection(query=query, top_k=resolved_top_k)
        if schema_selection.result is None:
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="schema_selection_failed",
                error_stage="schema_selection",
                error_message=schema_selection.validation_error or "Schema selection failed to return valid structured output.",
                candidates=candidates,
                schema_selection_raw=schema_selection.raw_response,
                schema_selection_valid_json=schema_selection.valid_json,
                answer="Schema selection failed to return valid structured output.",
            )

        sql_input = build_sql_generation_input_from_schema_selection(
            query=query,
            result=schema_selection.result,
            candidates=candidates,
        )
        sql_output = self.sql_generator.generate(sql_input)
        if sql_output.result is None:
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="sql_generation_failed",
                error_stage="sql_generation",
                error_message=sql_output.validation_error or "SQL generation failed to return valid structured output.",
                candidates=candidates,
                schema_selection=schema_selection.result,
                schema_selection_raw=schema_selection.raw_response,
                schema_selection_valid_json=schema_selection.valid_json,
                sql_input=sql_input,
                sql_output_raw=sql_output.raw_response,
                sql_output_valid_json=sql_output.valid_json,
                answer="SQL generation failed to return valid structured output.",
            )

        validation = self.validator.validate(sql_output.result)
        if not validation.syntax_valid or not validation.guardrail_valid:
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="validation_failed",
                error_stage="validation",
                error_message=validation.error or "SQL validation failed.",
                candidates=candidates,
                schema_selection=schema_selection.result,
                schema_selection_raw=schema_selection.raw_response,
                schema_selection_valid_json=schema_selection.valid_json,
                sql_input=sql_input,
                sql_output=sql_output.result,
                sql_output_raw=sql_output.raw_response,
                sql_output_valid_json=sql_output.valid_json,
                validation=validation,
                answer=validation.error or "SQL validation failed.",
            )

        if sql_output.result.sql.strip().lower() == "cannot_answer":
            answer = self.answer_generator.generate(
                AnswerGenerationInput(
                    query=query,
                    selected_tables=schema_selection.result.selected_tables,
                    table_schemas=self._serialize_table_schemas(sql_input),
                    sql=sql_output.result.sql,
                    sql_result=None,
                )
            ).strip()
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="completed",
                candidates=candidates,
                schema_selection=schema_selection.result,
                schema_selection_raw=schema_selection.raw_response,
                schema_selection_valid_json=schema_selection.valid_json,
                sql_input=sql_input,
                sql_output=sql_output.result,
                sql_output_raw=sql_output.raw_response,
                sql_output_valid_json=sql_output.valid_json,
                validation=validation,
                answer=answer,
            )

        execution = self.executor.execute(sql_output.result.sql)
        if not execution.executable:
            return self._build_result(
                query=query,
                intent_name=intent.name,
                safety=safety,
                status="execution_failed",
                error_stage="execution",
                error_message=execution.error or "SQL execution failed.",
                candidates=candidates,
                schema_selection=schema_selection.result,
                schema_selection_raw=schema_selection.raw_response,
                schema_selection_valid_json=schema_selection.valid_json,
                sql_input=sql_input,
                sql_output=sql_output.result,
                sql_output_raw=sql_output.raw_response,
                sql_output_valid_json=sql_output.valid_json,
                validation=validation,
                execution=execution,
                answer=execution.error or "SQL execution failed.",
            )

        sql_result = self._execution_to_sql_result(execution)
        answer = self.answer_generator.generate(
            AnswerGenerationInput(
                query=query,
                selected_tables=schema_selection.result.selected_tables,
                table_schemas=self._serialize_table_schemas(sql_input),
                sql=sql_output.result.sql,
                sql_result=sql_result,
            )
        ).strip()

        return self._build_result(
            query=query,
            intent_name=intent.name,
            safety=safety,
            status="completed",
            candidates=candidates,
            schema_selection=schema_selection.result,
            schema_selection_raw=schema_selection.raw_response,
            schema_selection_valid_json=schema_selection.valid_json,
            sql_input=sql_input,
            sql_output=sql_output.result,
            sql_output_raw=sql_output.raw_response,
            sql_output_valid_json=sql_output.valid_json,
            validation=validation,
            execution=execution,
            sql_result=sql_result,
            answer=answer,
        )

    def run(self, query: str, top_k: int | None = None) -> PipelineResponse:
        trace = self.run_with_trace(query=query, top_k=top_k)
        return self._trace_to_response(trace)
