import os
from typing import List, Dict, Any, Optional

class VectorStore:
    def __init__(self, db_path: Optional[str] = None):
        """
        Initializes ChromaDB with persistent storage and duplicate prevention.
        Falls back to in-memory store if chromadb is unavailable.
        """
        self.db_path = db_path or os.getenv('CHROMA_DB_PATH', './chroma_db')
        self._fallback_mode = False

        try:
            import chromadb
            self.client = chromadb.PersistentClient(path=self.db_path)
            self.collection = self.client.get_or_create_collection(name="activity_memory")
        except Exception as e:
            # In-memory mock store for headless testing or environments without chromadb compiled
            self._fallback_mode = True
            self._mock_docs = {}
            print(f"Notice: Running VectorStore in lightweight fallback mode ({e})")

    def add_data(self, documents: List[str], metadatas: List[Dict[str, Any]], ids: List[str], embeddings=None, batch_size=5000, overwrite=False) -> int:
        """
        Adds documents, metadatas, and IDs to the collection in batches with duplicate prevention.
        Returns the count of newly inserted or updated items.
        """
        if not documents:
            return 0

        if self._fallback_mode:
            added = 0
            for doc, meta, doc_id in zip(documents, metadatas, ids):
                if overwrite or doc_id not in self._mock_docs:
                    self._mock_docs[doc_id] = {"document": doc, "metadata": meta}
                    added += 1
            return added

        # Query existing IDs to prevent duplicates
        new_docs = []
        new_metas = []
        new_ids = []
        new_embs = [] if embeddings else None

        try:
            existing = self.collection.get(ids=ids)
            existing_ids = set(existing.get('ids', []))
        except Exception:
            existing_ids = set()

        for idx, (doc, meta, doc_id) in enumerate(zip(documents, metadatas, ids)):
            if doc_id in existing_ids and not overwrite:
                continue
            new_docs.append(doc)
            new_metas.append(meta)
            new_ids.append(doc_id)
            if embeddings:
                new_embs.append(embeddings[idx])

        if not new_ids:
            return 0

        for i in range(0, len(new_docs), batch_size):
            end = i + batch_size
            b_docs = new_docs[i:end]
            b_metas = new_metas[i:end]
            b_ids = new_ids[i:end]

            if new_embs:
                b_embs = new_embs[i:end]
                if hasattr(self.collection, 'upsert') and overwrite:
                    self.collection.upsert(documents=b_docs, metadatas=b_metas, ids=b_ids, embeddings=b_embs)
                else:
                    self.collection.add(documents=b_docs, metadatas=b_metas, ids=b_ids, embeddings=b_embs)
            else:
                if hasattr(self.collection, 'upsert') and overwrite:
                    self.collection.upsert(documents=b_docs, metadatas=b_metas, ids=b_ids)
                else:
                    self.collection.add(documents=b_docs, metadatas=b_metas, ids=b_ids)

        return len(new_ids)

    def query(self, query_text: str, n_results: int = 5) -> Dict[str, Any]:
        """
        Searches for the most similar documents to query_text.
        """
        if self._fallback_mode:
            # Simple keyword matching fallback
            scored = []
            q_words = query_text.lower().split()
            for doc_id, data in self._mock_docs.items():
                doc_lower = data["document"].lower()
                matches = sum(1 for w in q_words if w in doc_lower)
                scored.append((matches, doc_id, data["document"], data["metadata"]))
            scored.sort(key=lambda x: x[0], reverse=True)
            top = scored[:n_results]
            return {
                "ids": [[item[1] for item in top]],
                "documents": [[item[2] for item in top]],
                "metadatas": [[item[3] for item in top]]
            }

        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results

    def count(self) -> int:
        if self._fallback_mode:
            return len(self._mock_docs)
        return self.collection.count()


if __name__ == "__main__":
    vs = VectorStore()
    inserted = vs.add_data(
        documents=["Visited Antigravity page at 2:00 PM"],
        metadatas=[{"product": "Google Search", "time": "2026-03-20 14:00"}],
        ids=["id1"]
    )
    print(f"Inserted: {inserted} items. Query result:", vs.query("Antigravity"))
