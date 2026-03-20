class Retriever:
    def __init__(self, vector_store, llm_client):
        """
        Initializes the RAG retriever.
        """
        self.vs = vector_store
        self.llm = llm_client

    def search_and_reason(self, query, top_k=5):
        """
        Performs the RAG flow:
        1. Retrieve top-k chunks from ChromaDB.
        2. Construct a prompt with the context and query.
        3. Get reasoning from Mistral.
        """
        # 1. Retrieve
        results = self.vs.query(query, n_results=top_k)
        
        # results structure: {'documents': [[...]], 'metadatas': [[...]], ...}
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        
        if not documents:
            return "No relevant records found in your activity logs."

        context = "\n---\n".join(documents)
        
        # 2. Prompt construction
        system_prompt = (
            "You are a personal digital memory assistant. "
            "You have access to a user's activity logs (retrieved via RAG). "
            "Your goal is to answer questions about their past activities "
            "based ONLY on the provided context."
        )
        
        prompt = (
            f"Question: {query}\n\n"
            f"Here are the relevant activity records from the user's logs:\n\n"
            f"{context}\n\n"
            f"Please synthesize these records to answer the user's question. "
            f"Be precise about dates and products mentioned."
        )

        # 3. Mistral reasoning
        return self.llm.chat_completion(prompt, system_prompt=system_prompt)

if __name__ == "__main__":
    from src.memory.vector_store import VectorStore
    from src.llm.mistral_client import MistralClient
    
    vs = VectorStore()
    llm = MistralClient()
    rag = Retriever(vs, llm)
    # This assumes some data exists in Chroma
    # print(rag.search_and_reason("What have I been doing recently?"))
