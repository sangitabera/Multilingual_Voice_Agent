import asyncio
from app.agent.tools import load_mcp_tools


async def main():

    tools = await load_mcp_tools()

    print(f"Loaded {len(tools)} tools")

    for tool in tools:
        print(tool.name)
        print(tool.description)


if __name__ == "__main__":
    asyncio.run(main())