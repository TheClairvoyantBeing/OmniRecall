# OmniRecall: Your Local Digital Brain

A multimodal, RAG-powered personal intelligence tool that serves as a searchable extension of your memory. **OmniRecall** ingests your Google MyActivity, workspace documents, and visual media, utilizing **Mistral Large 3** to provide context-aware answers about your past digital interactions and research.

## 🚀 Quick Start (Step-by-Step)

Follow these steps to get the tool running on your system:

### 1. Set up a Virtual Environment
This keeps the project dependencies isolated from your main system.

```powershell
# Create the virtual environment
python -m venv venv

# Activate the virtual environment
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
Install all required libraries inside the activated environment.

```powershell
pip install sentence-transformers chromadb beautifulsoup4 pdfplumber python-dotenv requests
```

### 3. Configure the Environment (.env)
Create a `.env` file and add your NVIDIA API Key.

**Command to create `.env` via PowerShell:**
```powershell
echo "NVIDIA_API_KEY=your_key_here" > .env
```
*Note: Open the `.env` file and replace `your_key_here` with your actual key from [build.nvidia.com](https://build.nvidia.com/).*

### 4. Ingest and Search
Place your documents in the root or a folder, then:

```powershell
# Ingest a single file (HTML, PDF, MD, TXT, or Image)
python -m src.main ingest MyActivity.html

# Ingest an entire directory (like your docs folder) recursively
python -m src.main ingest docs --recursive

# Search your history and documentation
python -m src.main search "What are the core design principles mentioned in my docs?"
```

## 📸 Image & Document Support
The tool now supports:
- **Documents**: `.html`, `.pdf`, `.md`, `.txt`
- **Images**: `.jpg`, `.jpeg`, `.png` (Uses Mistral Vision to explain and index the visual content)
- [Stack](docs/STACK.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Design](docs/DESIGN.md)
- [Setup Guide](docs/SETUP.md)
