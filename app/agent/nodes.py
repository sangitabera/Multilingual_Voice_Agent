from app.llm.client import LLMClient
from app.prompts.system_prompt import system_prompt

llm_client = LLMClient(model='qwen2.5:3b')

from langchain_core.messages import SystemMessage


def create_agent(tools):

    model = llm_client.get_model()
    model_with_tools = model.bind_tools(tools)

    def agent_node(state):
        input_language = state.get('input_language', "unknown")
        output_language = state.get("output_language", "English")
        messages = state.get("messages", [])
        system_message = SystemMessage(content=system_prompt.format(output_language=output_language, input_language=input_language))

        messages = [system_message] + messages

        for i, message in enumerate(messages):
            print(
                f"[{i}] {type(message).__name__} | "
                f"content={getattr(message, 'content', '')} | "
                f"tool_calls={getattr(message, 'tool_calls', None)}"
            )

        response = model_with_tools.invoke(messages)
        print("\nResponse:", response)
        return {"messages": [response]}

    return agent_node

