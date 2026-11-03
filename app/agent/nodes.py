from app.llm.client import LLMClient
from app.prompts.system_prompt import system_prompt
from app.memory.service  import MemoryService
from langchain_core.messages import SystemMessage

llm_client = LLMClient()
memory_service = MemoryService()


def create_agent(tools):

    model = llm_client.get_model()

    print("\n========== LLM CONFIGURATION ==========")
    print("LLM CLIENT CLASS:", type(llm_client).__name__)
    print("MODEL CLASS:", type(model).__name__)
    print("MODEL NAME:", getattr(model, "model_name", "unknown"))
    print("======================================\n")
    
    model_with_tools = model.bind_tools(tools)

    def agent_node(state):
        input_language = state.get('input_language', "unknown")
        output_language = state.get("output_language", "English")
        long_term_memory = state.get("long_term_memory", "")
        conversation_messages = state.get("messages", [])
        system_message = SystemMessage(content=system_prompt.format(output_language=output_language, input_language=input_language, long_term_memory=long_term_memory))

        messages = [system_message, *conversation_messages]

        print("INPUT LANGUAGE :", repr(input_language))
        print("OUTPUT LANGUAGE:", repr(output_language))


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


async def memory_node(state):
    user_message = state.get("user_message", "")
    memories = memory_service.retrieve_memories(query=user_message, limit=5)

    formatted_memories = (memory_service.format_memories(memories))

    return {'long_term_memory': formatted_memories}