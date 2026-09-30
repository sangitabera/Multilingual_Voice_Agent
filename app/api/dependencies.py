from app.agent.service import VoiceAgent
from app.memory.service import MemoryService

_voice_agent = None
_memory_service = None

async def get_voice_agent() -> VoiceAgent:
    global _voice_agent
    if _voice_agent is None:
        _voice_agent = VoiceAgent()
        await _voice_agent.initialize()
    return _voice_agent


def get_memory_service() -> MemoryService:
    global _memory_service
    if _memory_service is None:
        _memory_service = MemoryService()
    return _memory_service