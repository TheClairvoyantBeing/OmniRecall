from sentence_transformers import SentenceTransformer
import os

class Embedder:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """
        Initializes the local embedding model.
        The model is cached locally on first use.
        """
        print(f"Loading embedding model: {model_name}...")
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text):
        """
        Returns the vector embedding for a single text string.
        """
        if isinstance(text, str):
            embedding = self.model.encode(text)
            return embedding.tolist()
        return None

    def embed_batch(self, texts):
        """
        Returns a list of vector embeddings for a list of strings.
        """
        embeddings = self.model.encode(texts)
        return embeddings.tolist()

if __name__ == "__main__":
    embedder = Embedder()
    test_text = "This is a test of the personal digital memory."
    vec = embedder.embed_text(test_text)
    print(f"Embedding size: {len(vec)}")
