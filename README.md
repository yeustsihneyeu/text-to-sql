# Text-to-SQL

This project turns a question in natural language into an SQL query for a SQLite database. After that, it runs the query and creates a short text answer.

By default, the project uses:

- database: [`data/olist.sqlite`](data/olist.sqlite)
- schema file: [`data/schema/olist.jsonl`](data/schema/olist.jsonl)
- web app: [`app.py`](app.py)

## How It Works

The main pipeline is in [`src/pipelines/pipeline.py`](src/pipelines/pipeline.py).

It does these steps:

1. checks the user question
2. finds useful tables
3. creates SQL
4. validates SQL
5. runs SQL on SQLite
6. creates a final answer

## Install

The project uses Python and the packages from [`requirements.txt`](requirements.txt).

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Model Setup

The project can work with:

- `ollama` by default
- `openai`

Example settings for `ollama`:

```bash
PIPELINE_PROVIDER=ollama
PIPELINE_OLLAMA_MODEL=mannix/defog-llama3-sqlcoder-8b:latest
OLLAMA_HOST=http://localhost:11434
```

Example settings for `openai`:

```bash
PIPELINE_PROVIDER=openai
PIPELINE_OPENAI_MODEL=gpt-4.1
OPENAI_API_KEY=your_api_key
```

You can also change these values:

```bash
PIPELINE_SCHEMA_PATH=data/schema/olist.jsonl
PIPELINE_DB_PATH=data/olist.sqlite
PIPELINE_TOP_K=8
PIPELINE_FETCH_LIMIT=100
GRADIO_SERVER_NAME=127.0.0.1
GRADIO_SERVER_PORT=7860
```

If you use a `.env` file, load it before you start the app.

## Run

```bash
python app.py
```

After start, the Gradio app is usually available at `http://127.0.0.1:7860`.

## Project Structure

```text
src/
  answer_generation/   # final answer generation
  eval/                # evaluation code
  models/              # LLM provider code
  pipelines/           # main pipeline
  prompts/             # prompts for each step
  schema_selection/    # table selection
  sql_execution/       # SQLite execution
  sql_generation/      # SQL generation and validation
data/
  eval/                # evaluation data
  schema/              # database schema
notebooks/             # notebooks
reports/               # evaluation reports
```

## Notes

- The pipeline is made for read-only database questions.
- There is already a local virtual environment folder called `texttosql/`, but for development it is better to use a separate local environment like `.venv/`.
