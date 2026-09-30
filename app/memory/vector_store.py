from pathlib import Path
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


class MemoryVectorStore:

    def __init__(self, collection_name: str = 'voice_ai_memoris', persist_directory: str = 'vector_db', embedding_model : str = "mxbai-embed-large:latest"):
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self.embeddings = OllamaEmbeddings(model=embedding_model)
        self.vector_store = Chroma(collection_name=collection_name, embedding_function=self.embeddings,
        persist_directory=str(self.persist_directory),)


    def add_memory(self, memory_id: int, content: str, memory_type: str, importance: int,):

        self.vector_store.add_texts(
            texts=[content],
            metadatas=[
                {
                    "memory_id": memory_id,
                    "memory_type": memory_type,
                    "importance": importance,
                }
            ],
            ids=[f"memory_{memory_id}"],)

        

    def search(self, query: str, limit: int = 5,):

        if not query.strip():
            return []

        results = self.vector_store.similarity_search_with_score(query, k=limit,)
        return results


    def delete_memory(self, memory_id: int,):
        self.vector_store.delete(ids=[f"memory_{memory_id}"])



    def clear(self):

        self.vector_store.delete_collection()
        self.vector_store = Chroma(
            collection_name = "voice_ai_memories",
            embedding_function = self.embeddings,
            persist_directory = str(self.persist_directory),)
