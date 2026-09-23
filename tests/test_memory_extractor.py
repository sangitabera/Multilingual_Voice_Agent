import pytest

from app.memory.database import initialize_memory_database
from app.memory.service import MemoryService

@pytest.mark.asyncio
async def test_memory_extraction():

    initialize_memory_database()
    service = MemoryService()

    result = await service.process_conversation(
        user_message=(
            "I am building AI engineering "
            "projects with LangGraph and MCP."),

        assistant_response=("That is a useful project direction."),
        thread_id="test-thread",
    )

    assert result is not None