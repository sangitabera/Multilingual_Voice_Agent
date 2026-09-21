from langchain_ollama import ChatOllama
from app.prompts.system_prompt import system_prompt


class LLMClient:
    def __init__(self, model: str = 'qwen2.5:3b'):
        self.model = ChatOllama(model=model, temperature=0.2)

    def get_model(self):
        return self.model
