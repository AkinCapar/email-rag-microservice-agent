import os
import json
from typing import List
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from app.core.config import settings

class RAGService:
    def __init__(self):
        """
        Initializes the RAG Service and sets up the local ChromaDB path.
        """
        
        self.embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=settings.OPENAI_API_KEY
        )
        self.persist_directory = "data/chroma_db"
        self.collection_name = "aura_threads_kb"
        self.vector_store = None

    def load_custom_documents(self, data_dir: str = "data") -> List[Document]:
        """
        A custom document loader that handles .txt, .md, and .json files dynamically.
        """
        documents = []
        
        for filename in os.listdir(data_dir):
            filepath = os.path.join(data_dir, filename)
            
            if not os.path.isfile(filepath):
                continue

            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # If it's a JSON file, convert it to a readable string format for the LLM
                    if filename.endswith('.json'):
                        data = json.loads(content)
                        content = json.dumps(data, indent=2)

                    doc = Document(
                        page_content=content,
                        metadata={"source": filename, "type": filename.split('.')[-1]}
                    )
                    documents.append(doc)
            except Exception as e:
                print(f"Warning: Could not read file {filename}. Error: {e}")
                
        return documents

    def initialize_and_index(self):
        """
        Loads files, chunks them, and saves them into the Chroma vector database.
        Run this only once or when documents change.
        """
        print("--- RAG: LOADING AND INDEXING KNOWLEDGE BASE ---")
        
        
        docs = self.load_custom_documents()
        if not docs:
            print("--- RAG ERROR: No documents found in data/ directory ---")
            return

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=600,    
            chunk_overlap=100, 
            separators=["\n\n", "\n", " ", ""]
        )
        splits = text_splitter.split_documents(docs)

        self.vector_store = Chroma.from_documents(
            documents=splits,
            embedding=self.embeddings,
            collection_name=self.collection_name,
            persist_directory=self.persist_directory
        )
        
        print(f"--- RAG: SUCCESS! Indexed {len(splits)} chunks into ChromaDB ---")

    def query(self, user_question: str, k: int = 3) -> str:
        """
        Searches the database for the 'k' most relevant chunks to the user's question.
        Returns the combined text of those chunks.
        """
        if not self.vector_store:
            # Reconnect to the existing database if it's already built on disk
            self.vector_store = Chroma(
                collection_name=self.collection_name,
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )

        
        results = self.vector_store.similarity_search(user_question, k=k)
        
        context_parts = []
        for doc in results:
            source = doc.metadata.get("source", "Unknown")
            context_parts.append(f"[Source: {source}]\n{doc.page_content}")
            
        return "\n\n---\n\n".join(context_parts)