from app.services.rag_service import RAGService

if __name__ == "__main__":
    rag = RAGService()
    rag.initialize_and_index()
    
    print("\n--- TESTING RAG RETRIEVAL ---")
    test_query = "What happens if I return an item to my original payment method?"
    result = rag.query(test_query)
    print(result)