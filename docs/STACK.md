# Tech Stack

| Layer | Tool | Why |
|---|---|---|
| **LLM** | Mistral Large 3 (NVIDIA API) | 256k context, native tool use, multimodal reasoning. |
| **HTML Parsing** | BeautifulSoup4 | Reliable extraction from structured Google Takeout HTML. |
| **PDF Parsing** | pdfplumber | Layout-aware text extraction for better chunking. |
| **Embeddings** | `sentence-transformers` | High-quality local embeddings (`all-MiniLM-L6-v2`). |
| **Vector DB** | ChromaDB | Simple, local, and supports metadata filtering. |
| **Env Management** | `python-dotenv` | Secure handling of API keys. |
| **API Client** | `requests` | Standard for calling NVIDIA's REST endpoints. |
