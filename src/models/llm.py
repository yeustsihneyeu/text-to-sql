import os
from dataclasses import dataclass, field
from typing import Any, Generic, Iterator, Literal, TypeVar

from pydantic import BaseModel, ValidationError


Provider = Literal["ollama", "openai"]
StructuredOutputT = TypeVar("StructuredOutputT", bound=BaseModel)


def _strip_code_fences(text: str) -> str:
    stripped = text.strip()

    if not stripped.startswith("```"):
        return stripped

    lines = stripped.splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].startswith("```"):
        lines = lines[:-1]

    return "\n".join(lines).strip()


@dataclass(slots=True)
class StructuredGenerationOutput(Generic[StructuredOutputT]):
    result: StructuredOutputT | None
    raw_response: str
    valid_json: bool
    validation_error: str | None = None


def _build_ollama_client(host: str) -> Any:
    try:
        from ollama import Client
    except ImportError as exc:
        raise ImportError(
            "The 'ollama' package is required to use Ollama models. Install it with 'pip install ollama'."
        ) from exc

    return Client(host=host)


def _build_openai_client(api_key: str | None, base_url: str | None) -> Any:
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise ImportError(
            "The 'openai' package is required to use OpenAI models. Install it with 'pip install openai'."
        ) from exc

    resolved_api_key = api_key or os.getenv("OPENAI_API_KEY")
    if not resolved_api_key:
        raise ValueError(
            "OPENAI_API_KEY is not set. Pass openai_api_key to ModelRegistry or export it in the environment."
        )

    return OpenAI(api_key=resolved_api_key, base_url=base_url)


@dataclass(slots=True)
class LLMModel:
    name: str
    provider: Provider
    client: Any

    def generate(self, prompt: str) -> str:
        if self.provider == "ollama":
            response = self.client.generate(model=self.name, prompt=prompt)
            return response.response

        if self.provider == "openai":
            response = self.client.responses.create(model=self.name, input=prompt)
            return response.output_text

        raise NotImplementedError(f"Unsupported provider: {self.provider}")

    def _generate_structured_with_ollama(
        self,
        prompt: str,
        output_model: type[StructuredOutputT],
    ) -> StructuredGenerationOutput[StructuredOutputT]:
        response = self.client.generate(
            model=self.name,
            prompt=prompt,
            format=output_model.model_json_schema(),
        )
        raw_response = response.response
        text = _strip_code_fences(raw_response)

        try:
            result = output_model.model_validate_json(text)
        except ValidationError as exc:
            return StructuredGenerationOutput(
                result=None,
                raw_response=raw_response,
                valid_json=False,
                validation_error=str(exc),
            )

        return StructuredGenerationOutput(
            result=result,
            raw_response=raw_response,
            valid_json=True,
        )

    def _generate_structured_with_openai(
        self,
        prompt: str,
        output_model: type[StructuredOutputT],
    ) -> StructuredGenerationOutput[StructuredOutputT]:
        response = self.client.responses.parse(
            model=self.name,
            input=prompt,
            text_format=output_model,
        )
        result = getattr(response, "output_parsed", None)
        raw_response = response.output_text

        if result is None:
            return StructuredGenerationOutput(
                result=None,
                raw_response=raw_response,
                valid_json=False,
                validation_error="OpenAI response did not contain a parsed structured output.",
            )

        return StructuredGenerationOutput(
            result=result,
            raw_response=raw_response,
            valid_json=True,
        )

    def generate_structured(
        self,
        prompt: str,
        output_model: type[StructuredOutputT],
    ) -> StructuredGenerationOutput[StructuredOutputT]:
        try:
            if self.provider == "ollama":
                return self._generate_structured_with_ollama(
                    prompt=prompt,
                    output_model=output_model,
                )

            if self.provider == "openai":
                return self._generate_structured_with_openai(
                    prompt=prompt,
                    output_model=output_model,
                )
        except Exception:
            pass

        response = self.generate(prompt=prompt)
        text = _strip_code_fences(response)

        try:
            result = output_model.model_validate_json(text)
        except ValidationError as exc:
            return StructuredGenerationOutput(
                result=None,
                raw_response=response,
                valid_json=False,
                validation_error=str(exc),
            )

        return StructuredGenerationOutput(
            result=result,
            raw_response=response,
            valid_json=True,
        )


@dataclass(slots=True)
class ModelRegistry:
    ollama: list[str] = field(default_factory=list)
    openai: list[str] = field(default_factory=list)
    ollama_host: str = "http://localhost:11434"
    openai_api_key: str | None = None
    openai_base_url: str | None = None

    def get_models(self) -> list[LLMModel]:
        models: list[LLMModel] = []

        if self.ollama:
            ollama_client = _build_ollama_client(self.ollama_host)
            models.extend(
                LLMModel(name=model_name, provider="ollama", client=ollama_client)
                for model_name in self.ollama
                if model_name
            )

        if self.openai:
            openai_client = _build_openai_client(
                api_key=self.openai_api_key,
                base_url=self.openai_base_url,
            )
            models.extend(
                LLMModel(name=model_name, provider="openai", client=openai_client)
                for model_name in self.openai
                if model_name
            )

        return models

    def __iter__(self) -> Iterator[LLMModel]:
        return iter(self.get_models())

    def __len__(self) -> int:
        return len(self.get_models())


# Backward-compatible aliases while the notebook still uses the old names.
Model = LLMModel
Constructor = ModelRegistry
