from app.memory.database import (
    initialize_memory_database,
)

from app.memory.repository import (
    MemoryRepository,
)


def test_memory_creation():

    initialize_memory_database()

    repository = MemoryRepository()

    memory = repository.create(
        content="User is learning AI engineering.",
        memory_type="goal",
        importance=5,
        source_thread_id="test-thread",
    )

    assert memory.id is not None

    assert (
        memory.content
        == "User is learning AI engineering."
    )

    assert memory.memory_type == "goal"


def test_memory_retrieval():

    initialize_memory_database()

    repository = MemoryRepository()

    memory = repository.create(
        content="User prefers Python.",
        memory_type="preference",
        importance=4,
    )

    retrieved = repository.get_by_id(
        memory.id
    )

    assert retrieved is not None

    assert (
        retrieved.content
        == "User prefers Python."
    )


def test_memory_delete():

    initialize_memory_database()

    repository = MemoryRepository()

    memory = repository.create(
        content="Temporary memory",
        memory_type="fact",
    )

    deleted = repository.delete(
        memory.id
    )

    assert deleted is True

    retrieved = repository.get_by_id(
        memory.id
    )

    assert retrieved is None