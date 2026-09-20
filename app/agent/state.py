from typing import TypedDict

class AgentState(TypedDict):
    # user input
    user_message: str

    # language information
    input_language: str
    output_language: str

    # voice configuration
    selected_voice: str
    selected_locale: str

    # agent
    response: str

    # future tool information
    tool_name: str
    tool_input: str
    tool_result: str

    # conversation
    messages: list