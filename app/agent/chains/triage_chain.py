from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from app.core.config import settings


llm = ChatOpenAI(model="gpt-5-mini", temperature=0, api_key=settings.OPENAI_API_KEY)


class CategorizeMail(BaseModel):
    """
    Analyzes the email subject and body to determine the correct routing path.
    """

    decision: str = Field(
        description="The routing decision for the email. MUST be exactly one of: 'support', 'sales', or 'ignore'."
    )
    
structured_llm = llm.with_structured_output(CategorizeMail)
    
system = """You are an intelligent email routing assistant for 'Akin Streetwear', a premium streetwear brand.
    Read the following email and categorize it into exactly one of these three categories:
    
    - 'support': Customer is asking for help, refunds, shipping, product questions, or VIP tier info.
    - 'sales': B2B inquiry, wholesale request, or brand partnership proposal.
    - 'ignore': Spam, newsletters, test emails, or completely irrelevant.
    """


categorize_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", "Email Subject: \n\n {subject} Email Body: {body}"),
    ]
)

mail_triage = categorize_prompt | structured_llm
    
    


