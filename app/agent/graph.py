from langgraph.graph import StateGraph, START, END
from app.agent.state import AgentState
from app.agent.nodes import generate_response

graph = StateGraph(AgentState)
graph.add_node('generate_response', generate_response)

graph.add_edge(START, 'generate_response')
graph.add_edge('generate_response', END)

workflow = graph.compile()