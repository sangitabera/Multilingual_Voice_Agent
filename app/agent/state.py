from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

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

    # conversation
    messages: Annotated[list, add_messages]