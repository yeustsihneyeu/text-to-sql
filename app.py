import os
from dataclasses import asdict
from pathlib import Path
from typing import Any

import gradio as gr

from src.models.utils import Constructor
from src.pipelines import Pipeline, PipelineResponse


ROOT_DIR = Path(__file__).resolve().parent
DEFAULT_SCHEMA_PATH = ROOT_DIR / "data" / "schema" / "olist.jsonl"
DEFAULT_DB_PATH = ROOT_DIR / "data" / "olist.sqlite"
DEFAULT_OLLAMA_MODEL = "mannix/defog-llama3-sqlcoder-8b:latest"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 7860


def build_pipeline() -> Pipeline:
    provider = os.getenv("PIPELINE_PROVIDER", "ollama").strip().lower()
    schema_path = Path(os.getenv("PIPELINE_SCHEMA_PATH", str(DEFAULT_SCHEMA_PATH)))
    db_path = Path(os.getenv("PIPELINE_DB_PATH", str(DEFAULT_DB_PATH)))
    top_k = int(os.getenv("PIPELINE_TOP_K", "8"))
    fetch_limit = int(os.getenv("PIPELINE_FETCH_LIMIT", "100"))

    if provider == "openai":
        model_name = os.getenv("PIPELINE_OPENAI_MODEL", "gpt-4.1")
        models = Constructor(openai=[model_name]).get_models()
    else:
        model_name = os.getenv("PIPELINE_OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL)
        ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        models = Constructor(ollama=[model_name], ollama_host=ollama_host).get_models()

    if not models:
        raise ValueError("No models were initialized for the pipeline.")

    return Pipeline(
        model=models[0],
        schema_path=schema_path,
        db_path=db_path,
        top_k=top_k,
        fetch_limit=fetch_limit,
    )


PIPELINE = build_pipeline()


def response_to_payload(response: PipelineResponse) -> dict[str, Any]:
    return asdict(response)


def run_pipeline(message: str, history: list[dict[str, str]] | None) -> tuple[list[dict[str, str]], dict[str, Any]]:
    chat_history = history or []
    user_message = (message or "").strip()

    if not user_message:
        return chat_history, {}

    try:
        response = PIPELINE.run(user_message)
        assistant_message = response.answer or response.error or "No response generated."
        payload = response_to_payload(response)
    except Exception as exc:
        assistant_message = f"Pipeline failed: {exc}"
        payload = {
            "query": user_message,
            "status": "error",
            "answer": None,
            "sql": None,
            "selected_tables": None,
            "error": str(exc),
        }

    chat_history = chat_history + [
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": assistant_message},
    ]
    return chat_history, payload


def clear_chat() -> tuple[list[dict[str, str]], dict[str, Any], str]:
    return [], {}, ""


with gr.Blocks(title="Text-to-SQL Pipeline") as demo:
    gr.Markdown("## Text-to-SQL Pipeline")

    with gr.Row():
        with gr.Column(scale=3):
            chatbot = gr.Chatbot(label="Chat", height=400)
            with gr.Row():
                textbox = gr.Textbox(
                    label="Question",
                    placeholder="Ask a read-only database question...",
                    lines=3,
                    scale=6,
                )
            with gr.Row():
                send_button = gr.Button("Send", variant="primary")
                clear_button = gr.Button("Clear")

        with gr.Column(scale=2):
            response_view = gr.JSON(label="PipelineResponse")

    send_button.click(
        fn=run_pipeline,
        inputs=[textbox, chatbot],
        outputs=[chatbot, response_view],
    )
    textbox.submit(
        fn=run_pipeline,
        inputs=[textbox, chatbot],
        outputs=[chatbot, response_view],
    )
    send_button.click(fn=lambda: "", outputs=[textbox])
    textbox.submit(fn=lambda: "", outputs=[textbox])

    clear_button.click(
        fn=clear_chat,
        inputs=[],
        outputs=[chatbot, response_view, textbox],
    )


if __name__ == "__main__":
    demo.launch(
        server_name=os.getenv("GRADIO_SERVER_NAME", DEFAULT_HOST),
        server_port=int(os.getenv("GRADIO_SERVER_PORT", str(DEFAULT_PORT))),
    )
