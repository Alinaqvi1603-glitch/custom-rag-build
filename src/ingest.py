## Chunking document info for the RAG system

def load_document(filepath):
    """Reads a document from the given file path and returns its content as one bg string."""
    with open(filepath, 'r', encoding='utf-8') as file:
        content = file.read()
    return content

def chunk_by_qa(text):
        """Splits an FAQ into one chunk per Q&A pair (pairs are separated by a blank line)."""
        chunks = []
        qa_pairs = text.strip().split('\n\n')  # Split by double newlines
        for pair in qa_pairs:
            if pair.strip():  # Ensure the pair is not empty
                chunks.append(pair.strip())
        return chunks

def chunk_document(content, chunk_size=400, overlap=50):
    """Splits the document content into chunks of specified size with overlap."""
    chunks = []
    start = 0
    while start < len(content):
        end = min(start + chunk_size, len(content)) 
        chunk = content[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap  # Move start forward by chunk_size minus overlap
    return chunks

if __name__ == "__main__":
    # Example usage
    filepath = 'data/source_docs/faq.txt'  # Replace with your document path
    content = load_document(filepath)
    chunks = chunk_document(content, chunk_size=100, overlap=20)
    
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}:\n{chunk}\n{'-'*40}")

        

