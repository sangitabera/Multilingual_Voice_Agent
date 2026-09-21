import asyncio

from langchain_core.messages import HumanMessage

from app.agent.tools import load_mcp_tools
from app.agent.graph import workflow


async def main():

    tools = await load_mcp_tools()
    print("\nAvailable tools:")
    for tool in tools:
        print(f"- {tool.name}")


    result = await workflow.ainvoke({"messages": [HumanMessage(content="What is 125 * 48?")]})

    print("\nAgent response:")

    for message in result["messages"]:
        print(f"{message.__class__.__name__}:")
        print(message.content)


if __name__ == "__main__":
    asyncio.run(main())