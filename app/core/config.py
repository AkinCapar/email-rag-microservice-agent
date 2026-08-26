from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    GOOGLE_APPLICATION_CREDENTIALS: str = "credentials.json"
    
    OPENAI_API_KEY: str

    PINECONE_API_KEY: str

    LANGCHAIN_TRACING_V2: str = "true"
    LANGSMITH_ENDPOINT: str = "https://api.smith.langchain.com"
    LANGSMITH_API_KEY: str
    LANGCHAIN_PROJECT: str = "email-RAG-microservice-agent"
    TAVILY_API_KEY: str
    HF_TOKEN: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore" 
    )

settings = Settings()