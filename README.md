# DocQA: question answering over your documents

A small RAG service: retrieval over Markdown files, source citations, and a refusal when nothing relevant is found.

## Run
    pip install -r requirements.txt
    uvicorn app.main:app --reload    # open http://localhost:8000/docs
    python evaluate.py
    python -m pytest

## Options (environment variables)
- `LLM_URL`, `LLM_MODEL`, `LLM_API_KEY`: generate answers with an OpenAI-compatible chat endpoint. Without them, the best passage is returned.
- `EMBED_MODEL`: use embeddings (first `pip install sentence-transformers`). The 0.1 score cut-off is set for TF-IDF, so retune it.

## Deploy with Render
1. Push this project to GitHub.
2. Create a new Render Web Service from the repository.
3. Render detects the Dockerfile automatically.
4. Deploy and open the generated URL.

The container uses Render's `PORT` environment variable. No additional environment variables are required for the built-in document index.

## Limits
Demo data and a 4-question check, not a benchmark. The index is in memory. No authentication.
