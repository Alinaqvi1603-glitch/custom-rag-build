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
    answerable = [
        "Can I order food on Monday?",
        "Do you deliver?",
        "Do you cater weddings?",
        "Can you set up a buffet for my event?",
        "How long ahead do I order a whole lamb?",
        "What is your phone number?",
        "Are you open late on Saturday?",
        "Where are you located?",
        "Is the food halal?",
    ]
    not_in_faq = [
        "Do you sell sushi?",
        "Do you have parking?",
        "Do you have gluten-free options?",
        "How much does a large pizza cost?",
    ]

    print("IN FAQ")
    for q in answerable:
        chunks, distances = retrieve_relevant_chunks(q, n_results=1)
        matched = chunks[0].splitlines()[0]
        print(f"{distances[0]:.4f}  {q}  ->  {matched}")

    print("\nNOT IN FAQ")
    for q in not_in_faq:
        chunks, distances = retrieve_relevant_chunks(q, n_results=1)
        matched = chunks[0].splitlines()[0]
        print(f"{distances[0]:.4f}  {q}  ->  {matched}")