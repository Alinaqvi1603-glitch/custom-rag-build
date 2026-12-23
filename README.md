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

`src/retrieve.py` runs a few example questions, including some the FAQ can't answer, to see what comes back when there is no right answer. Add your own to the lists at the bottom.

If you edit the FAQ, delete the `chroma_db` folder before running `src/store.py` again.

## Results

I tested retrieval with 32 customer questions, each matched to the FAQ entries that answer it.

| | Before | After |
|---|---|---|
| Right entry first | 25/32 (78%) | 28/32 (88%) |
| Right entry in the top 3 | 31/32 | 32/32 |

The fix was in the data, not the code. "Where are you located?" was matching the delivery entry, because the FAQ said "Where is Paras Ruoka located?" and customers say "you". Rewording the entries the way customers talk fixed it. Changing how the chunks were embedded, for example using only the question, did not beat the original setup.

It's a small test set, and I reworded the FAQ after seeing some of the misses, so treat the numbers as a guide.

A distance cutoff won't be enough to say "I don't know". Some questions the FAQ can't answer score closer than some it can.

To run the test:

```bash
python eval/retrieval_eval.py
```

## Status

Working: chunking, embeddings, storage, retrieval and a retrieval test.

Next:

- LLM answers based on the retrieved chunks
- a way to say "I don't know", using the prompt as well as a distance cutoff
- evaluation of the answers with RAGAS, and a comparison with the platform's own knowledge base
