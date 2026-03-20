# Architecture

The system follows a standard RAG (Retrieval-Augmented Generation) pipeline:

```mermaid
graph TD
    A[MyActivity.html / PDFs / DOCs] --> B[Parser Layer]
    B --> C[Chunker + Embedder]
    C --> D[ChromaDB (Local)]
    E[User Query] --> F[Retriever]
    D --> F
    F --> G[Mistral Large 3 (NVIDIA API)]
    G --> H[Response]
```

### 1. Ingestion Layer
- **HTML Parser**: Specifically tuned for Google MyActivity entries.
- **PDF Parser**: Extracts text and handles layout.
- **Chunker**: Splits text into manageable sizes while retaining metadata (timestamp, source).

### 2. Memory Layer
- **Embedder**: Converts text chunks into 384-dimensional vectors.
- **Vector Store**: Stores vectors and metadata, allowing for similarity search.

### 3. reasoning Layer
- **LLM Client**: Communicates with the NVIDIA API to generate answers based on retrieved context.
