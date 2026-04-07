from dataclasses import dataclass

from src.prompts.prompt import Prompt
from src.models.llm import LLMModel
from src.answer_generation.classes import AnswerGenerationInput
from src.prompts.answer_generation_prompt import build_answer_prompt_vars


@dataclass(slots=True)
class AnswerGenerator():
    model: LLMModel
    prompt: Prompt  

    def generate(self, input: AnswerGenerationInput):
        return self.model.generate(
            self.prompt.render(**build_answer_prompt_vars(input))
        )
