from langgraph.graph import StateGraph, END
from app.agent.state import GraphState
from app.agent.nodes.triage_node import categorize_email
from app.agent.nodes.support_node import support_email
from app.agent.nodes.ignore_node import handle_ignore_node
from app.agent.nodes.sales_node import sales_email
from app.agent.nodes.draft_node import create_draft
from app.services.rag_service import RAGService

rag_service = RAGService()


workflow = StateGraph(GraphState)

workflow.add_node("categorize", categorize_email)
workflow.add_node("support_handler", support_email)
workflow.add_node("sales_handler", sales_email)
workflow.add_node("ignore_handler", handle_ignore_node)
workflow.add_node("draft_email", create_draft)

workflow.set_entry_point("categorize")

workflow.add_conditional_edges(
    "categorize",
    lambda x: x["next_step"], 
    {
        "support": "support_handler",
        "sales": "sales_handler",
        "ignore": "ignore_handler"
    }
)

workflow.add_edge("support_handler", END)
workflow.add_edge("sales_handler", END)
workflow.add_edge("ignore_handler", END)
workflow.add_edge("support_handler", "draft_email")
workflow.add_edge("draft_email", END)

app_graph = workflow.compile()



if __name__ == "__main__":
    app_graph.get_graph().draw_mermaid_png(output_file_path="graph.png")
        