import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from app.prompts.system_prompt import system_prompt

load_dotenv()

class LLMClient:
    def __init__(self, model: str = "openai/gpt-oss-120b"):

        self.model = ChatGroq(
            model=model,
            temperature=0.2,
            api_key=os.getenv("GROQ_API_KEY")
        )


    def get_model(self):
        return self.model
