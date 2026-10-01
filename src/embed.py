import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # Load environment variables from .env file
client = OpenAI()  # Initialize OpenAI client

def get_embedding(text, model="text-embedding-3-small"):
    """Sends text to OpenAI, returns its embedding vector."""
    response = client.embeddings.create(
        input=text,
        model=model
    )
    return response.data[0].embedding

if __name__ == "__main__":
    from ingest import load_document, chunk_document
    # Example usage
    filepath = 'data/source_docs/faq.txt'  # Replace with your document path
    content = load_document(filepath)
    chunks = chunk_document(content, chunk_size=100, overlap=20)

    vector = get_embedding(chunks[0])  # Get embedding for the first chunk
    print(f"Chunk text: {chunks[0][:50]}...")  # Print first 50 characters of the chunk
    print(f"Vector length: {len(vector)}")  # Print length of the vector
    print(f"First 5 elements: {vector[:5]}...")  # Print first 5 elements of the vector


