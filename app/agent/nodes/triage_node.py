from typing import Any, Dict

from app.agent.chains.triage_chain import mail_triage
from app.agent.state import GraphState

def categorize_email(state: GraphState) -> Dict[str, Any]:
    """
    Step 1: Reads the incoming email and uses the Pydantic-backed LLM 
    to strictly classify it as 'support', 'sales', or 'ignore'.
    """
    print(f"--- AI AGENT: CLASSIFYING INCOMING EMAIL FROM {state.get('sender', 'Unknown')} ---")
    
    subject = state["subject"]
    body = state["body"]

    result = mail_triage.invoke({
            "subject": subject,
            "body": body
        })
        
    category = result.decision
    
    print(f"--- AI DECISION: {category.upper()} ---")
    return {"next_step": category}