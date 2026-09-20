from ollama import chat
from prompts.system_prompt import system_prompt


class LLMClient:
    def __init__(self, model: str = 'gemma3:4b'):
        self.model = model

    def generate(self, user_message: str, output_language: str,) -> str:

        prompt = system_prompt.format(output_language=output_language)
        
        response = chat(model=self.model,
        messages=[
            {'role': 'system',  'content': prompt},
            {'role': "user", "content": user_message}
        ])
        return response['message']['content']