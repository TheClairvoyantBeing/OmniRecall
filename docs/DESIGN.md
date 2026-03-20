# Design

### 1. UX Strategy
- **CLI First**: Simple, powerful command-line interface for ingestion and searching.
- **Verbose Ingestion**: Clear progress tracking as thousands of activity entries are parsed and indexed.
- **Source Citations**: Every answer from the AI will reference the specific activity (date, product) it used as context.

### 2. Data Design
- **Activity Entry**: Each entry in `MyActivity.html` is treated as a discrete atomic unit.
- **Metadata**:
  - `timestamp`: To allow chronological filtering.
  - `product`: Google Search, YouTube, Maps, etc.
  - `source`: Filename or URL.

### 3. Interaction Flow
1. **Command**: `python src/main.py search "What was I looking for?"`
2. **Process**:
   - Query → Embedding.
   - Vector Store → Top 5 relevant activities.
   - LLM → Synthesis into a human-readable answer.
