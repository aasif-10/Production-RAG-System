# Production RAG System

Small runnable examples of PDF loading, basic RAG, hybrid retrieval, and
semantic chunking.

## Project layout

```text
app/
  loaders/            PDF loading
  pipelines/          Basic RAG pipeline
  retrieval/          Hybrid retrieval
  chunking/           Semantic chunking
  config.py           Shared paths and environment configuration
data/                 Input PDFs and the local Chroma database
requirements.txt      Python dependencies grouped by purpose
```

## Setup

From the project root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Groq API key:

```text
GROQ_API_KEY=your_api_key
```

## Run an example

Put the input PDFs in `data/` using these filenames:

- `sample.pdf` for document loading, basic RAG, and semantic chunking
- `hybrid_search_test.pdf` for hybrid search

Run these commands from the project root:

```powershell
python -m app.loaders.document_loaders
python -m app.pipelines.rag_pipeline
python -m app.retrieval.hybrid_search
python -m app.chunking.semantic_chunking
```

The examples save their local Chroma database to `data/chroma_db/`.
