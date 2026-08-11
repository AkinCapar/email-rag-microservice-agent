from app.agent.state import GraphState
from typing import Any, Dict
from app.services.email_service import GmailService


gmail_service = GmailService()

def handle_ignore_node(state: GraphState) -> Dict[str, Any]:
    """
    Step 2 (If Ignore): Moves the irrelevant email to the 'ignored' label.
    """
    print("--- AI AGENT: IRRELEVANT EMAIL DETECTED ---")
    
    email_id = state.get("email_id")
    
    if email_id:
        print("--- AI AGENT: MOVING EMAIL TO 'IGNORED' FOLDER ---")
        
        gmail_service.move_email(email_id, "ignored")
        
    return {
        "final_response": "Mail ignored and moved to 'ignored' label.",
        "next_step": "completed"
    }
