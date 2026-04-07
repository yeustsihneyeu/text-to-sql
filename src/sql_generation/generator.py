from dataclasses import dataclass, field

from src.prompts.prompt import Prompt
from src.sql_generation.classes import SqlGenerationInput
from src.models.llm import LLMModel
from src.prompts.sql_generation_prompt import sql_generation_prompt, to_sql_generation_prompt_vars


@dataclass(slots=True)
class SqlGenerator():
    model: LLMModel
    prompt: Prompt  

    def generate(self, input: SqlGenerationInput):
        return self.prompt.generate_structured(model=self.model, **to_sql_generation_prompt_vars(input))