import aiosqlite

from langgraph.graph import StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from app.agent.state import AgentState
from app.agent.tools import load_mcp_tools
from app.agent.nodes import create_agent, memory_node


async def build_workflow():

    # Load MCP tools
    client, tools = await load_mcp_tools()

    print("Loaded MCP tools:")
    for tool in tools:
        print("-", tool.name)

    # Create nodes
    agent_node = create_agent(tools)
    tool_node = ToolNode(tools)

    # Build graph
    graph = StateGraph(AgentState)

    graph.add_node("agent", agent_node)
    graph.add_node("tools", tool_node)
    graph.add_node('memory', memory_node)

    graph.add_edge(START, "memory")
    graph.add_edge('memory', 'agent')

    graph.add_conditional_edges(
        "agent",
        tools_condition
    )

    graph.add_edge("tools", "agent")

    # IMPORTANT:
    # Create AsyncSqliteSaver inside the same event loop
    # that will execute workflow.ainvoke()
    conn = await aiosqlite.connect("checkpoints.db")

    checkpointer = AsyncSqliteSaver(conn)

    workflow = graph.compile(
        checkpointer=checkpointer
    )

    return workflow, client, conn