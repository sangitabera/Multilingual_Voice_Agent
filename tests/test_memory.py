import asyncio

from app.agent.service import VoiceAgent


async def main():

    agent = VoiceAgent()

    thread_id = "test-conversation-001"

    result1 = await agent.process(
        user_message="What is 25 multiplied by 48?",
        output_language="English",
        thread_id=thread_id,
    )

    print("\nFIRST RESPONSE:")
    print(result1["response"])

    result2 = await agent.process(
        user_message="Now add 300 to that.",
        output_language="English",
        thread_id=thread_id,
    )

    print("\nSECOND RESPONSE:")
    print(result2["response"])


if __name__ == "__main__":
    asyncio.run(main())