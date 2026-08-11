from typing import Any, Dict

from app.agent.chains.support_chain import support_chain
from app.agent.state import GraphState
from app.services.rag_service import RAGService
from app.services.email_service import GmailService


gmail_service = GmailService()


rag_service = RAGService()


def support_email(state: GraphState) -> Dict[str, Any]:
    """
    Step 2 (If Support): Queries the RAG knowledge base for relevant documents 
    and drafts an email response based strictly on that information.
    """

    print("--- AI AGENT: RESEARCHING KNOWLEDGE BASE (RAG) ---")

    user_query = state.get("body", "")
    retrieved_context = rag_service.query(user_query, k=3)

    response = support_chain.invoke({
        "context": retrieved_context,
        "body": user_query
    })

    email_id = state.get("email_id")
    
    if email_id:
        gmail_service.mark_as_read(email_id)

    return {
        "final_response": response.content,
        "retrieved_docs": [retrieved_context]
    }
