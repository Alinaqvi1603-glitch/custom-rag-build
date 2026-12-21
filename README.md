# custom-rag-build

I build voice agents, and they answer questions from the voice platform's built-in knowledge base. I wanted to know if my own retrieval setup could do better, so I'm building one from scratch in Python.

The test data is a FAQ from a real restaurant, with questions like opening hours, delivery and catering.

## How it works

1. `src/ingest.py` loads the FAQ and splits it into chunks. There are two ways to chunk: fixed size with overlap, or one chunk per question and answer.
2. `src/embed.py` turns text into a vector with OpenAI's `text-embedding-3-small`.
3. `src/store.py` saves the chunks and vectors in ChromaDB, using cosine distance.
4. `src/retrieve.py` takes a question and returns the closest chunks with their distances.

I started with fixed size chunks and moved to one chunk per question and answer, so an answer never gets cut in half.

## Run it

You need an OpenAI API key.

```bash
pip install -r requirements.txt
echo "OPENAI_API_KEY=your-key" > .env
python src/store.py
python src/retrieve.py
```

To try your own question, change `query` at the bottom of `src/retrieve.py`. The default one asks about something the restaurant doesn't sell, to see what comes back when there is no right answer.

## Status

Working: chunking, embeddings, storage, retrieval.

Next:

- LLM answers based on the retrieved chunks
- a distance cutoff, so it can say "I don't know"
- evaluation with RAGAS, and a comparison with the platform's own knowledge base
