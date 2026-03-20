# OmniRecall Setup Instructions

### 1. Prerequisites
- Python 3.10+
- NVIDIA API Key

### 2. Step-by-Step Installation

#### A. Create a Virtual Environment
We recommend using a virtual environment to manage dependencies:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### B. Install Requirements
```powershell
pip install sentence-transformers chromadb beautifulsoup4 pdfplumber python-dotenv requests
```

#### C. Create and Configure .env
Initialize your environment file with this command:
```powershell
echo "NVIDIA_API_KEY=your_key_here" > .env
```
Then, open `.env` and paste your key.

### 3. Usage Examples

**Ingesting your Documentation Folder:**
```bash
python -m src.main ingest docs --recursive
```

**Ingesting an Image:**
```bash
python -m src.main ingest personal_id.jpg
```

**Searching:**
```bash
python -m src.main search "Summarize the design principles in my docs" --top_k 5
```
