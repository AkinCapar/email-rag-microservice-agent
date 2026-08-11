import pytest
from unittest.mock import patch
from app.api.routes import process_emails


@pytest.mark.asyncio

@patch("app.api.routes.gmail_service") 
@patch("app.api.routes.app_graph")
async def test_process_emails_success(mock_app_graph, mock_gmail_service):
    """
    Test Scenario: The inbox has 1 unread 'support' email.
    Goal: Verify if the system correctly fetches the email, routes it to the AI agent,
    and returns the expected success response without actually calling Gmail or OpenAI.
    """
    mock_gmail_service.get_unread_emails.return_value = [
        {
            "id": "12345",
            "subject": "Shipping Delay",
            "sender": "customer@test.com",
            "snippet": "Where is my package?"
        }
    ]
    
    mock_app_graph.invoke.return_value = {
        "next_step": "support_handler",
        "final_response": "Your package is on the way."
    }
    
    response = await process_emails()
    
    assert response["status"] == "success"
    assert response["total_processed"] == 1
    
    first_result = response["results"][0]
    assert first_result["email_subject"] == "Shipping Delay"
    assert first_result["ai_decision"] == "support_handler"
    assert first_result["ai_draft"] == "Your package is on the way."
    