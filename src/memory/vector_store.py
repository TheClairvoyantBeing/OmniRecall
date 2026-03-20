import chromadb
from chromadb.config import Settings
import os

class VectorStore:
    def __init__(self, db_path='./chroma_db'):
        """
        Initializes ChromaDB with persistent storage.
        """
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(name="activity_memory")

    def add_chunks(self, chunks, metadata_list, ids):
        """
        Adds text chunks to the vector store.
        Note: We let Chroma use its DEFAULT embedding function if we don't pass embeddings,
        but since we have a custom Embedder, we should pass them or use our Embedder as the EF.
        For simplicity, we'll implement it such that the caller passes pre-computed embeddings.
        """
        # Alternatively, we can just pass the strings if we use Chroma's built-in Ef
        # But for full control, we'll pass embeddings from memory/embedder.py
        pass

    def add_data(self, documents, metadatas, ids, embeddings=None, batch_size=5000):
        """
        Adds documents, metadatas, and IDs to the collection in batches.
        ChromaDB has a max batch size (often 5461).
        """
        for i in range(0, len(documents), batch_size):
            end = i + batch_size
            batch_docs = documents[i:end]
            batch_metas = metadatas[i:end]
            batch_ids = ids[i:end]
            
            if embeddings:
                batch_embs = embeddings[i:end]
                self.collection.add(
                    documents=batch_docs,
                    metadatas=batch_metas,
                    ids=batch_ids,
                    embeddings=batch_embs
                )
            else:
                self.collection.add(
                    documents=batch_docs,
                    metadatas=batch_metas,
                    ids=batch_ids
                )
        print(f"Successfully added {len(documents)} items in { (len(documents) // batch_size) + 1} batches.")

    def query(self, query_text, n_results=5):
        """
        Searches for the most similar documents to the query_text.
        """
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results

if __name__ == "__main__":
    vs = VectorStore()
    vs.add_data(
        documents=["Visited Antigravity page at 2:00 PM"],
        metadatas=[{"product": "Google Search", "time": "2026-03-20 14:00"}],
        ids=["id1"]
    )
    print("Test query result:", vs.query("Antigravity"))
