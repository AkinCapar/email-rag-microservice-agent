from typing import List, Dict, TypedDict, Annotated
import operator

class GraphState(TypedDict):
    """
    Represents the state of our graph.
    This is the 'memory' that travels between different nodes (steps) of the agent.
    """
    
    email_id: str
    subject: str
    sender: str
    body: str
    
    retrieved_docs: Annotated[List[str], operator.add]
    
    final_response: str
    
    next_step: str