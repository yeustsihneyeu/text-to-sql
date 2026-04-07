from dataclasses import dataclass

import sqlglot
from sqlglot import expressions as exp
from sqlglot.errors import ParseError

from src.sql_generation.classes import ValidationCheck, ValidationOutput, SqlGenerationOutput


@dataclass(slots=True)
class SqlValidator():
    dialect: str = "sqlite"
    
    # syntax sql validation (sqlglot)
    def syntax_validate(self, sql: str):
        try:
            parsed = sqlglot.parse_one(sql, dialect="sqlite")
            return ValidationCheck(
                ok=True,
                details={"expression_type": parsed.key},
            )
        except ParseError as exc:
            return ValidationCheck(ok=False, error=str(exc))


    # guardrail - safety check
    def guardrail(self, sql: str):
        try:
            statements = sqlglot.parse(sql, dialect="sqlite")
        except ParseError as exc:
            return ValidationCheck(ok=False, error=str(exc))

        if len(statements) != 1:
            return ValidationCheck(ok=False, error="Only a single SQL statement is allowed.")

        statement = statements[0]
        forbidden = (exp.Insert, exp.Update, exp.Delete, exp.Drop, exp.Create, exp.Alter)
        if isinstance(statement, forbidden) or any(statement.find(kind) for kind in forbidden):
            return ValidationCheck(ok=False, error="Only read-only SQL is allowed.")

        allowed = (exp.Select, exp.Union, exp.Except, exp.Intersect, exp.Subquery)
        if not isinstance(statement, allowed):
            return ValidationCheck(ok=False, error=f"Unsupported root expression: {statement.key}")

        return ValidationCheck(ok=True)


    def validate(self, output: SqlGenerationOutput):
        syntax = self.syntax_validate(output.sql)
        if not syntax.ok:
            return ValidationOutput(
                sql=output.sql,
                syntax_valid=False,
                guardrail_valid=False,
                error=syntax.error
            )

        safety = self.guardrail(output.sql)
        if not safety.ok:
            return ValidationOutput(
                sql=output.sql,
                syntax_valid=True,
                guardrail_valid=False,
                error=safety.error
            )

        return ValidationOutput(
            sql=output.sql,
            syntax_valid=True,
            guardrail_valid=True,
            error=None
        )
