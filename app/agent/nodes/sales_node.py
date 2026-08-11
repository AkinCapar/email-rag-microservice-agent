from typing import Any, Dict
from app.agent.state import GraphState
from app.services.email_service import GmailService

gmail_service = GmailService()

def sales_email(state: GraphState) -> Dict[str, Any]:
    """
    Step 2 (If Sales): Moves the sales/partnership email to the 'sales' label.
    """
    print("--- AI AGENT: SALES/PARTNERSHIP EMAIL DETECTED ---")
    
    email_id = state.get("email_id")
    
    if email_id:
        print("--- AI AGENT: MOVING EMAIL TO 'SALES' FOLDER ---")
        
        gmail_service.move_email(email_id, "sales")
        
    return {
        "final_response": "Mail categorized as sales and moved to 'sales' label.",
        "next_step": "completed"
    }