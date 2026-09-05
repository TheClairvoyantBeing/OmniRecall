from typing import Dict, Any, Optional

class Retriever:
    def __init__(self, vector_store, llm_client):
        """
        Initializes the RAG retriever with vector store and LLM client.
        """
        self.vs = vector_store
        self.llm = llm_client

    def build_context_with_citations(self, documents: list, metadatas: list, max_char_budget: int = 12000) -> str:
        """
        Formats retrieved documents with explicit source, timestamp, and product citations.
        Caps context to max_char_budget to prevent exceeding model context windows.
        """
        context_parts = []
        current_len = 0

        for idx, (doc, meta) in enumerate(zip(documents, metadatas)):
            src = meta.get("source", "unknown") if isinstance(meta, dict) else "unknown"
            prod = meta.get("product", "") if isinstance(meta, dict) else ""
            ts = meta.get("timestamp", "") if isinstance(meta, dict) else ""
            
            header = f"[Record #{idx+1} | Source: {src}"
            if prod:
                header += f" | Product: {prod}"
            if ts:
                header += f" | Timestamp: {ts}"
            header += "]"

            block = f"{header}\n{doc}\n"
            if current_len + len(block) > max_char_budget:
                break
            context_parts.append(block)
            current_len += len(block)

        return "\n---\n".join(context_parts)

    def search_and_reason(self, query: str, top_k: int = 5) -> str:
        """
        Performs the RAG flow:
        1. Retrieve top-k chunks from VectorStore.
        2. Construct a prompt with structured citations and query.
        3. Get reasoning from Mistral.
        """
        # 1. Retrieve
        results = self.vs.query(query, n_results=top_k)
        
        documents = results.get('documents', [[]])[0]
        metadatas = results.get('metadatas', [[]])[0]
        
        if not documents:
            return "No relevant records found in your activity logs."

        context = self.build_context_with_citations(documents, metadatas)
        
        # 2. Prompt construction
        system_prompt = (
            "You are a personal digital memory assistant. "
            "You have access to the user's past activity logs, notes, and records retrieved via RAG. "
            "Answer the user's inquiry based ONLY on the provided verified context. "
            "When answering, explicitly cite the source file, product, and timestamp where available."
        )
        
        prompt = (
            f"Question: {query}\n\n"
            f"Here are the relevant retrieved activity records from memory:\n\n"
            f"{context}\n\n"
            f"Synthesize these records to directly answer the user's question with precise source citations."
        )

        # 3. Reasoning
        return self.llm.chat_completion(prompt, system_prompt=system_prompt)
