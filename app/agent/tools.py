from langchain.mcp import MCPAdapter
from fastmcp import Client

from mcp_servers.utility.server import mcp as utility_tools


async def load_mcp_tools():

    client = Client(utility_tools)
    await client.__aenter__()

    adapter = MCPAdapter(client)

    tools = await adapter.list_tools()

    return client, tools



