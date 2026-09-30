from app.memory.extractor import MemoryExtractor
from app.memory.repository import MemoryRepository
from app.memory.vector_store import MemoryVectorStore

class MemoryService:

    def __init__(self):

        self.extractor = MemoryExtractor()
        self.repository = MemoryRepository()
        self.vector_store = MemoryVectorStore()


    async def process_conversation(self, user_message: str, assistant_response: str, thread_id: str) -> dict:
        """Extract and save useful long-term memory."""

        extracted = await self.extractor.extract(user_message=user_message, assistant_response=assistant_response)

        if not extracted["should_remember"]:
            return {
                "saved": False,
                "memory": None,
                "reason": "No useful long-term memory detected.",
            }


        memory = extracted["memory"]

        # DUPLICATE CHECK
        existing = (self.repository.find_similar_content(memory["content"]))

        if existing:
            return {
                "saved": False,
                "memory": existing,
                "reason": "Memory already exists.",
            }


    
        # SAVE MEMORY
        saved_memory = self.repository.create(
            content=memory["content"],
            memory_type=memory["memory_type"],
            importance=memory["importance"],
            source_thread_id=thread_id,
        )

        self.vector_store.add_memory(
            memory_id=saved_memory.id,
            content=saved_memory.memory_type,
            memory_type=saved_memory.memory_type,
            importance=saved_memory.importance,
        )

        return {
            "saved": True,
            "memory": saved_memory,
            "reason": "New memory saved.",
        }


    def retrieve_memories(self, query: str, limit: int = 5, min_importance : int = 2,) -> list:
        results = self.vector_store.search(query=query, limit=limit)
        memories = []

        for document, score in results:
            importance = int(document.metadata.get("importance", 3, ))
            if importance < min_importance:
                continue
            memory_id = int(document.metadata['memory_id'])
            memory = self.repository.get_by_id(memory_id=memory_id)
            if memory is not None:
                memories.append(memory)
        return memories


    def format_memories(self, memories: list) -> str:
        """Convert retrieved memories into a compact prompt-friendly format."""

        if not memories:
            return "No relevant long-term memories found."

        lines = []
        for memory in memories:
            lines.append(f"- {memory.content}")

        return "\n".join(lines)



    def get_all_memories(self) -> list:
        return self.repository.get_all()


    def get_memories_by_type(self, memory_type: str) -> list:
        return self.repository.get_by_type(memory_type)


    def delete_memory(self, memory_id: int) -> bool:
        deleted = self.repository.delete(memory_id)
        if deleted:
            self.vector_store.delete_memory(memory_id=memory_id)
        return self.deleted


    def clear_all_memories(self) -> int:
        deleted_count = self.repository.delete_all()
        self.vector_store.clear()
        return deleted_count


    def get_memory_count(self) -> int:
        return self.repository.count()


    def rebuild_vector_index(self):
        memories = self.repository.get_all()
        self.vector_store.clear()

        for memory in memories:
            self.vector_store.add_memory(
                memory_id=memory.id,
                content=memory.content,
                memory_type=memory.memory_type,
                importance=memory.importance,
            )
        return len(memories)