from embed import get_embedding
from store import collection

def retrieve_relevant_chunks(query, n_results=3):
    """Retrieves the most relevant document chunks based on the query."""
    query_embedding = get_embedding(query)  # Get embedding for the query
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    return results['documents'][0], results['distances'][0]  # Return the list of relevant document chunks

if __name__ == "__main__":
    query = "Can I order food on Monday?"
    relevant_chunks, distances = retrieve_relevant_chunks(query)

    print(f"Questiion: {query}\n")
    for chunk, distance in zip(relevant_chunks, distances):
        print(f"Distance: {distance:.4f}")
        print(chunk)
        print("-" * 40)