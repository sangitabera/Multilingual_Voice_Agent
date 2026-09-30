from app.memory.database import initialize_memory_database
from app.memory.service import MemoryService


def test_semantic_memory_retrieval():

    initialize_memory_database()
    service = MemoryService()

    memory = service.repository.create(
        content=(
            "User is building a multilingual "
            "voice AI assistant using LangGraph and MCP."),
        memory_type="project",
        importance=5,
    )

    service.vector_store.add_memory(
        memory_id=memory.id,
        content=memory.content,
        memory_type=memory.memory_type,
        importance=memory.importance,
    )

    results = service.retrieve_memories(
        query=(
            "What AI system am I currently "
            "developing?"), limit=3,)

    assert len(results) > 0