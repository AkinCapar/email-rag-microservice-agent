from typing import Dict, Any, List
from fastapi import APIRouter, HTTPException
from app.services.email_service import GmailService
from app.agent.graph import app_graph  

router = APIRouter()

gmail_service = GmailService()

@router.get("/process-emails", response_model=Dict[str, Any])
async def process_emails() -> Dict[str, Any]:
    """
    Orchestrator endpoint that:
    1. Fetches unread emails from Gmail.
    2. Feeds each email into the AI Agent (LangGraph).
    3. Returns the AI's classification and draft response.
    """
    try:
        unread_emails: List[Dict[str, Any]] = gmail_service.get_unread_emails(max_results=1)
        
        if not unread_emails:
            return {
                "status": "success", 
                "message": "No new unread emails found in the inbox.",
                "results": []
            }

        processed_results: List[Dict[str, Any]] = []

        for email in unread_emails:
            initial_state = {
                "email_id": email.get('id'),
                "subject": email.get('subject'),
                "sender": email.get('sender'),
                "body": email.get('snippet'),  
                "retrieved_docs": [],
                "final_response": "",
                "next_step": ""
            }

            final_output = app_graph.invoke(initial_state)
            
            
            processed_results.append({
                "email_subject": email.get('subject'),
                "from": email.get('sender'),
                "ai_decision": final_output.get("next_step"),
                "ai_draft": final_output.get("final_response")
            })

        return {
            "status": "success",
            "total_processed": len(processed_results),
            "results": processed_results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent Processing Error: {str(e)}")