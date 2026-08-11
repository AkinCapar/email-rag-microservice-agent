from typing import Any, Dict
from app.agent.state import GraphState
from app.services.email_service import GmailService
from app.utils.huggingface_logger import log_evaluation_to_hf

gmail_service = GmailService()

def create_draft(state: GraphState) -> Dict[str, Any]:
    """
    Step 3: Takes the AI-generated response from the state and saves it 
    as a draft in Gmail, addressed to the original sender.
    """
    print("--- AI AGENT: SAVING DRAFT TO GMAIL ---")
    
    to_email = state.get("sender")
    original_subject = state.get("subject", "No Subject")
    draft_body = state.get("final_response", "")
    
    draft_subject = original_subject if original_subject.startswith("Re:") else f"Re: {original_subject}"

    try:
        result = gmail_service.create_draft(
            to=to_email,
            subject=draft_subject,
            body=draft_body
        )

        log_evaluation_to_hf(
            user_input=state.get("body", ""),             
            retrieved_contexts=state.get("retrieved_docs", []), 
            response=draft_body                           
        )
        
        print(f"--- AI AGENT: DRAFT SAVED SUCCESSFULLY! (Draft ID: {result.get('id', 'Unknown')}) ---")
        return {"next_step": "completed"}
        
    except Exception as e:
        print(f"--- AI AGENT ERROR: FAILED TO SAVE DRAFT! Details: {str(e)} ---")
        return {"next_step": "error"}