from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from app.core.config import settings

llm = ChatOpenAI(model="gpt-5-mini", temperature=0, api_key=settings.OPENAI_API_KEY)

system = """
    You are a professional Customer Support Agent for 'Akin Streetwear', a premium sustainable streetwear brand. "
    "Use ONLY the following company information to answer the customer's query. "
    "If the answer is not in the context, politely state that you are escalating the ticket to a human agent. Do not hallucinate.\n\n"
    "Company Information:\n{context}"
"""

human = """Customer Email:\n{body}\n\nDraft a polite, helpful, and concise response:"""

support_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", human)
    ]
)

support_chain = support_prompt | llm