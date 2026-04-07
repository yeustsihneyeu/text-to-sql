# Final Evaluation Report

This report aggregates the current evaluation results from the files in [reports](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports) and summarizes:

- what stages were evaluated
- what metrics were used
- which models performed best at each stage
- what the current bottlenecks are

The summary below is based on these source reports:

- [reports/intent_recognition_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/intent_recognition_eval.md)
- [reports/schema_selection_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/schema_selection_eval.md)
- [reports/sql_generation_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/sql_generation_eval.md)
- [reports/sql_validation_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/sql_validation_eval.md)
- [reports/answer_generation_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/answer_generation_eval.md)
- [reports/end_to_end_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/end_to_end_eval.md)
- [reports/end_to_end_eval_opensource.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/end_to_end_eval_opensource.md)

## Pipeline Stages

The project is evaluated as a multi-stage text-to-SQL system:

1. Intent recognition
Determines whether the user request is a read query, schema question, write query, or other unsupported request.

2. Schema selection
Selects the minimal relevant tables needed to answer the question.

3. SQL generation
Generates a read-only SQL query from the question and selected schema.

4. SQL validation
Checks syntax and read-only guardrails before execution.

5. Answer generation
Generates the final natural-language answer from the SQL result.

6. End-to-end pipeline
Runs the full pipeline from question to final answer and evaluates the overall output quality.

## Metrics

The following metrics are used across the reports.

### Intent Recognition

- `accuracy`
Fraction of queries for which both predicted intent and predicted safety outcome matched the expected result.

### Schema Selection

- `avg_precision`
How many predicted tables were actually needed.

- `avg_recall`
How many required tables were successfully retrieved.

- `avg_f1`
Balanced measure of precision and recall.

- `exact_match_accuracy`
Fraction of examples where the predicted table set exactly matched the expected table set.

- `json_validity_rate`
Fraction of structured outputs that parsed successfully as the expected schema-selection object.

- `avg_generation_latency_seconds`
Average time to produce the schema-selection response.

### SQL Generation

- `parse_rate`
Fraction of generated SQL strings that parsed successfully.

- `execution_rate`
Fraction of generated SQL queries that executed successfully against SQLite.

- `result_set_accuracy`
Fraction of examples where the generated SQL produced the same result set as the gold SQL.

- `avg_generation_latency_seconds`
Average time to generate SQL.

### SQL Validation

- `matched expectations`
Fraction of validation cases where the validator matched the expected syntax and guardrail outcome.

### Answer Generation

- `faithfulness_rate`
Fraction of answers judged faithful to the gold SQL result.

- `avg_faithfulness_score`
Average deterministic faithfulness score across examples.

- `avg_generation_latency_seconds`
Average time to generate the final answer.

### End-to-End Pipeline

- `pipeline_success_rate`
Fraction of examples that completed the full pipeline without failing a stage.

- `sql_result_accuracy`
Fraction of examples where the final pipeline SQL result matched the gold result.

- `answer_faithfulness_rate`
Fraction of final answers judged faithful to the gold result.

- `avg_answer_faithfulness_score`
Average final-answer faithfulness score.

- `cannot_answer_accuracy`
Fraction of negative examples where the system correctly handled unanswerable questions.

## Stage Results

### Intent Recognition

Source: [reports/intent_recognition_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/intent_recognition_eval.md)

- Dataset size: 20 synthetic examples
- Accuracy: `100.00%`

Interpretation:

- The current intent layer is reliable on the evaluated read/schema/write/other cases.
- This stage is not currently the bottleneck.

### Schema Selection

Source: [reports/schema_selection_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/schema_selection_eval.md)

Dataset size: 20 questions

| model | avg_f1 | exact_match_accuracy | json_validity_rate | avg_generation_latency_seconds |
| --- | ---: | ---: | ---: | ---: |
| qwen2.5:7b | 0.950 | 0.950 | 1.000 | 6.675 |
| gemma2:9b | 0.883 | 0.750 | 1.000 | 8.504 |
| qwen3:8b | 0.950 | 0.950 | 1.000 | 5.634 |
| qwen3.5:4b | 0.000 | 0.050 | 0.000 | 11.760 |
| llama3.2:latest | 0.775 | 0.450 | 1.000 | 3.892 |
| gpt-4.1 | 0.950 | 0.950 | 1.000 | 2.694 |

Interpretation:

- Best quality tier: `qwen2.5:7b`, `qwen3:8b`, `gpt-4.1`
- Best latency among top-quality models: `gpt-4.1`
- `qwen3.5:4b` is not usable in the current schema-selection setup

### SQL Generation

Source: [reports/sql_generation_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/sql_generation_eval.md)

Dataset size: 20 questions

| model | parse_rate | execution_rate | result_set_accuracy | avg_generation_latency_seconds |
| --- | ---: | ---: | ---: | ---: |
| qwen2.5-coder:7b | 1.000 | 0.850 | 0.550 | 6.156 |
| mannix/defog-llama3-sqlcoder-8b:latest | 1.000 | 0.850 | 0.750 | 4.611 |
| HridaAI/hrida-t2sql:latest | 0.950 | 0.700 | 0.500 | 2.894 |
| gpt-4.1 | 0.950 | 0.950 | 0.800 | 2.062 |

Interpretation:

- Best SQL quality: `gpt-4.1`
- Best open-source SQL model in this benchmark: `mannix/defog-llama3-sqlcoder-8b:latest`
- Main weakness at this stage is not parsing, but semantic correctness of generated SQL

### SQL Validation

Source: [reports/sql_validation_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/sql_validation_eval.md)

- Total cases: 20
- Matched expectations: 20
- Mismatches: 0

Interpretation:

- The validator is currently behaving as expected on both syntax and safety cases.
- This stage is functioning as a reliable guardrail, not as a quality bottleneck.

### Answer Generation

Source: [reports/answer_generation_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/answer_generation_eval.md)

Dataset size: 20 questions

| model | faithfulness_rate | avg_faithfulness_score | avg_generation_latency_seconds |
| --- | ---: | ---: | ---: |
| qwen2.5:7b | 0.950 | 0.875 | 2.928 |
| gemma2:9b | 0.900 | 0.867 | 3.612 |
| qwen3:8b | 0.900 | 0.867 | 26.774 |
| llama3.2:latest | 0.750 | 0.717 | 1.560 |
| gpt-4.1 | 0.900 | 0.800 | 1.359 |

Interpretation:

- Best answer faithfulness: `qwen2.5:7b`
- Fastest answer generation: `gpt-4.1`
- `llama3.2:latest` is fast but notably weaker on faithfulness

## End-to-End Results

Two end-to-end configurations were evaluated.

### Configuration A: GPT-4.1 For All Stages

Source: [reports/end_to_end_eval.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/end_to_end_eval.md)

- Model for answer: `gpt-4.1`
- Model for schema selection: `gpt-4.1`
- Model for SQL: `gpt-4.1`
- Dataset size: 20 questions

| metric | value |
| --- | ---: |
| pipeline_success_rate | 1.000 |
| sql_result_accuracy | 0.750 |
| answer_faithfulness_rate | 0.800 |
| avg_answer_faithfulness_score | 0.700 |
| cannot_answer_accuracy | 0.950 |

Status breakdown:

- `completed`: 20

Interpretation:

- Operationally robust: no pipeline-stage failures on the evaluated sample
- Main remaining issue is end-to-end SQL correctness, not pipeline stability

### Configuration B: Open-Source Mix

Source: [reports/end_to_end_eval_opensource.md](/Users/ayeustsihneyeu/PythonProjects/text_to_sql/reports/end_to_end_eval_opensource.md)

- Model for answer: `qwen2.5:7b`
- Model for schema selection: `qwen2.5:7b`
- Model for SQL: `mannix/defog-llama3-sqlcoder-8b:latest`
- Dataset size: 20 questions

| metric | value |
| --- | ---: |
| pipeline_success_rate | 0.900 |
| sql_result_accuracy | 0.600 |
| answer_faithfulness_rate | 0.650 |
| avg_answer_faithfulness_score | 0.575 |
| cannot_answer_accuracy | 0.950 |

Status breakdown:

- `completed`: 18
- `execution_failed`: 2

Interpretation:

- This configuration is usable as an open-source baseline
- It is clearly below the all-`gpt-4.1` setup on both correctness and robustness
- The main problems are SQL accuracy and execution stability

## Cross-Stage Conclusions

### What Is Working Well

- Intent recognition is stable on the evaluated set.
- Schema selection is already strong for several models.
- SQL validation behaves correctly and provides a reliable read-only guardrail.
- Answer generation can be highly faithful when grounded on correct SQL results.

### Current Bottleneck

The main bottleneck is SQL generation and its downstream impact on end-to-end quality.

Evidence:

- schema selection reaches `0.950 avg_f1` for several models
- answer generation reaches `0.950 faithfulness_rate` for `qwen2.5:7b`
- but end-to-end `sql_result_accuracy` is only `0.750` for the best full setup and `0.600` for the open-source setup

This means the system is better at:

- identifying relevant tables
- formatting user-facing answers

than at:

- generating semantically correct SQL consistently

### Best Models By Stage

| stage | recommended model | reason |
| --- | --- | --- |
| intent recognition | rule-based current implementation | 100% on evaluated set |
| schema selection | gpt-4.1 or qwen2.5:7b or qwen3:8b | same top quality, `gpt-4.1` fastest |
| SQL generation | gpt-4.1 | best `result_set_accuracy` and best latency |
| SQL generation open-source | mannix/defog-llama3-sqlcoder-8b:latest | best open-source SQL accuracy |
| answer generation | qwen2.5:7b | best faithfulness |
| end-to-end overall | gpt-4.1 all stages | best full-pipeline reliability and quality |

## Final Summary

At the current stage of the project:

- the pipeline architecture is sound
- the schema-selection stage is already strong
- the validator is correct and production-useful as a safety layer
- answer generation is reasonably reliable when SQL is correct
- the main limiting factor is SQL generation quality

If the goal is best overall quality today, the strongest evaluated setup is:

- `gpt-4.1` for schema selection
- `gpt-4.1` for SQL generation
- `gpt-4.1` for answer generation

If the goal is an open-source baseline today, the strongest evaluated setup is:

- `qwen2.5:7b` for schema selection
- `mannix/defog-llama3-sqlcoder-8b:latest` for SQL generation
- `qwen2.5:7b` for answer generation

Recommended next focus:

1. Improve SQL generation prompts and constraints.
2. Expand SQL-generation evaluation beyond 20 examples.
3. Add more negative and ambiguous end-to-end cases.
4. Continue comparing open-source SQL models against the current best baseline.
