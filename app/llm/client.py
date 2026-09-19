from ollama import chat

class LLMClient:
    def __init__(self, model: str = 'gemma3:4b'):
        self.model = model

    def generate(self, user_message: str) -> str:
        response = chat(model=self.model,
                        messages=[
                            {
                                'role': 'user',
                                'content': user_message
                            }
                        ],
        )
        return response['message']['content']