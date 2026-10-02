from datetime import datetime
from app.memory.database import get_connection
from app.memory.models import Memory

class MemoryRepository:
    def create(self, content: str, memory_type: str, importance: int = 3, source_thread_id: str | None = None) -> Memory:
        now = datetime.now().isoformat()
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO memories(
            content,
            memory_type,
            importance,
            source_thread_id,
            created_at,
            updated_at
            )
            VALUES (?,?,?,?,?,?)
            """,
            (
                content,
                memory_type,
                importance,
                source_thread_id,
                now,
                now
            )
        )

        memory_id = cursor.lastrowid
        connection.commit()
        connection.close()
        return Memory(
            id = memory_id,
            content=content,
            memory_type=memory_type,
            importance=importance,
            source_thread_id=source_thread_id,
            created_at=now,
            updated_at=now
        )


    def get_by_id(self, memory_id: int) -> Memory | None:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM memories
            WHERE id = ?
            """,
            (memory_id,)
        )

        row = cursor.fetchone()
        connection.close()

        if row is None:
            return None

        return self._row_to_memory(row)


    def get_all(self) -> list[Memory]:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM memories
            ORDER BY importance
            DESC , updated_at DESC
            """
        )

        rows = cursor.fetchall()
        connection.close()

        return [self._row_to_memory(row) for row in rows]



    def get_by_type(self, memory_type: str) -> list[Memory]:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM memories
            WHERE memory_type = ?
            ORDER BY 
            importance DESC,
            updated_at DESC
            """,
            (memory_type,)
        )

        rows = cursor.fetchall()
        connection.close()
        return [self._row_to_memory(row) for row in rows]



    def delete(self, memory_id: int) -> bool:

        connection = get_connection()
        cursor = connection.cursor()
        clean_id = int(str(memory_id).strip())

        cursor.execute(
            """
            DELETE FROM memories
            WHERE id = ?
            """,
           [clean_id]
        )
        deleted = cursor.rowcount > 0
        connection.commit()
        connection.close()
        return deleted


    def delete_all(self) -> None:
        connection = get_connection()
        cursor = connection.cursor()
        
        cursor.execute(
            """
            DELETE FROM memories
            """
            )
        deleted = cursor.rowcount > 0
        connection.commit()
        connection.close()


    def _row_to_memory(self, row) -> Memory:
        return Memory(
            id = row['id'],
            content=row['content'],
            memory_type=row['memory_type'],
            importance=row['importance'],
            source_thread_id=row['source_thread_id'],
            created_at = row['created_at'],
            updated_at=row['updated_at']
        )


    def find_similar_content(self, content: str) -> Memory | None:
        connection = get_connection()
        cursor = connection.cursor()
        
        cursor.execute(
            """
            SELECT *
            FROM memories
            WHERE LOWER(content) = LOWER(?)
            LIMIT 1
            """,
            (content.strip(),)
        )
        row = cursor.fetchone()
        connection.close()

        if row is None:
            return None

        return self._row_to_memory(row=row)


    def search(self, query: str, limit: int = 5) -> list[Memory]:
        """
        Retrieve memories using simple keyword matching.
        This is intentionally a lightweight V3 implementation.
        Later we can replace this with embedding-based semantic retrieval.
        """

        query = query.strip()

        if not query:
            return []

        words = [word.lower() for word in query.split() if len(word.strip()) >= 3]

        if not words:
            return []

        connection = get_connection()
        cursor = connection.cursor()

        conditions = []
        parameters = []

        for word in words:
            conditions.append('LOWER(content) LIKE ?')
            parameters.append(f"%{word}%")
        where_clause = " OR ".join(conditions)

        sql = f"""
            SELECT *
            FROM memories
            WHERE {where_clause}
            ORDER BY 
               importance DESC,
               updated_at DESC
            LIMIT ?
            """
        parameters.append(limit)

        cursor.execute(sql, parameters, )
        rows = cursor.fetchall()
        connection.close()

        return [self._row_to_memory(row) for row in rows]


    def count(self) -> int:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM memories
            """
        )

        count = cursor.fetchone()[0]
        connection.close()

        return count