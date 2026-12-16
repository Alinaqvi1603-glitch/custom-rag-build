import chromadb
from ingest import load_document, chunk_document, chunk_by_qa
from embed import get_embedding

client = chromadb.PersistentClient(path="chroma_db")  # Initialize ChromaDB client with persistent storage
collection = client.get_or_create_collection(         # Get or create a collection for document chunks
    name="document_chunks",
    metadata={"hnsw:space": "cosine"}
) # Get or create a collection for document chunks

def store_chunks_with_embeddings(chunks):
    """Stores each chunk and its embedding in the ChromaDB collection."""
    for i, chunk in enumerate(chunks):
        embedding = get_embedding(chunk)  # Get embedding for the chunk
        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"chunk_{i}"]
        )
    print(f"Stored {len(chunks)} chunks in the collection.")


if __name__ == "__main__":
    # Example usage
    filepath = 'data/source_docs/faq.txt'  # Replace with your document path
    content = load_document(filepath)
    chunks = chunk_by_qa(content)
    
    store_chunks_with_embeddings(chunks)  # Store chunks and their embeddings in ChromaDB

    print(f"Collection now has {collection.count()} items.")  # Print the number of documents in the collection