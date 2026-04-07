from dataclasses import dataclass
from src.models.utils import LLMModel, StructuredGenerationOutput
from src.schema_selection.prefilter import SchemaPrefilter
from src.prompts.prompt import Prompt
from src.schema_selection import (
    SchemaPrefilter,
    SchemaSelectionOutput,
    format_candidates,
)

@dataclass(slots=True)
class Selector():
    prefilter: SchemaPrefilter
    prompt: Prompt
    model: LLMModel


    def schema_selection(self, query: str, top_k: int = 5) -> StructuredGenerationOutput[SchemaSelectionOutput]:
        candidates = self.prefilter.rank(query=query, top_k=top_k)
        return self.prompt.generate_structured(
            model=self.model,
            query=query,
            formatted_candidates="\n\n".join(format_candidates(candidates)),
        )
