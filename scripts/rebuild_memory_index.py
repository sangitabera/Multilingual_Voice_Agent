from app.memory.database import initialize_memory_database
from app.memory.service import MemoryService

def main():
    initialize_memory_database()
    service = MemoryService()
    count = service.rebuild_vector_index()

    print(f"Successfully indexed {count} memories.")


if __name__ == "__main__":
    main()