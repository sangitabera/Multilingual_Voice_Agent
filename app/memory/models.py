from dataclasses import dataclass
from typing import Optional

@dataclass
class Memory:
    id: Optional[int]

    content: str
    memory_type: str

    importance: int
    source_thread_id: Optional[str]

    created_at: str
    updated_at: str