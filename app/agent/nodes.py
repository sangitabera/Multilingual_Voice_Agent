from app.llm.client import LLMClient


llm = LLMClient(model='gemma3:4b')

def generate_response(state):
    user_message = state['user_message']
    output_languages = state.get('output_language', "English")
    response = llm.generate(user_message = user_message, output_language = output_languages)
    print("Response", response)
    return {'response': response}