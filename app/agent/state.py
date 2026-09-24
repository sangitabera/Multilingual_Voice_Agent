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

    # long - term memory
    long_term_memory : str

    # conversation
    messages: Annotated[list[BaseMessage], add_messages]