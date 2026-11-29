import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

class LLMService:
    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ-API-KEY not found")
        
        self.llm = ChatGroq(
            model="qwen/qwen3.8-27b",
            api_key= api_key,
            temperature=0.4
        )
    
    def generate_response(self, message):
        response = self.llm.invoke(message)
        return response
