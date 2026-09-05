# OmniRecall: Your Local Digital Brain 🧠

> **Multimodal, RAG-powered personal intelligence tool for digital memory retrieval.**

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![AI](https://img.shields.io/badge/Mistral-Large_3-purple.svg)
![VectorDB](https://img.shields.io/badge/ChromaDB-latest-orange.svg)

OmniRecall serves as a searchable extension of your memory. It ingests Google MyActivity, workspace documents, and visual media, using **Mistral Large 3** and **NVIDIA NIM** to provide context-aware answers about your past digital interactions.

## 🏗️ Architecture
```mermaid
graph TD
    A[Google MyActivity / Docs / Images] --> B[Ingestion Pipeline]
    B --> C[Mistral Vision / Text Extractors]
    C --> D[ChromaDB Vector Store]
    D --> E[RAG Query Engine]
    E --> F[Mistral Large 3 / NVIDIA NIM]
    F --> G[Contextual Answer]
```

## ✨ Features
- **Multimodal Ingestion:** Supports PDF, HTML, Markdown, and Images (Vision-powered).
- **RAG-Powered:** Contextual retrieval from your own data for accurate answers.
- **Privacy-First:** Local indexing with ChromaDB.
- **Enterprise Polish:** Modular design with ingestion, search, and storage layers.

## 🛠️ Tech Stack
- **LLM:** Mistral Large 3 via NVIDIA NIM
- **Embeddings:** Sentence Transformers
- **Vector Store:** ChromaDB
- **Parsing:** BeautifulSoup4, PDFPlumber, Mistral Vision

## 🚀 Quick Start
### With Docker (Recommended)
```bash
# Build the image
docker build -t omnirecall .

# Run a search (requires .env with NVIDIA_API_KEY)
docker run --env-file .env omnirecall search "What did I research yesterday?"
```

### Manual Setup
```bash
# 1. Setup venv
python -m venv venv
.\venv\Scripts\Activate.ps1

# 2. Install deps
pip install -r requirements.txt

# 3. Ingest data
python -m src.main ingest my_docs/

# 4. Search
python -m src.main search "Explain the project structure."
```

## 📄 License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Repository Standardization

This repository was standardized on 2026-09-05 under the ownership of [TheClairvoyantBeing](https://github.com/TheClairvoyantBeing).

### Changes applied

- Added a consistent `.gitignore` hygiene section covering IDE metadata (`.idea/`, `.vscode/`), Python caches, Node dependencies, build output, virtual environments, coverage output, `.env` files, and `reviews.md`.
- Ensured `requirements.txt` exists. Existing dependency declarations were preserved; repositories without detected Python dependencies contain a clearly marked placeholder.
- Standardized the repository license to the GNU Affero General Public License v3 (AGPLv3), with TheClairvoyantBeing as the copyright holder. AGPLv3 requires corresponding source to remain available when covered software is distributed or provided as a network service.
- This section records the repository-level maintenance changes; existing project-specific setup, usage, architecture, and development documentation remains above.
