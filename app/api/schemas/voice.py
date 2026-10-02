from pydantic import BaseModel

class VoiceResponse(BaseModel):
    success: bool
    thread_id : str

    transcript: str
    input_language: str

    output_language: str
    selected_locale: str
    selected_voice: str

    response: str
    audio_url: str | None = None
    
    memory_saved: bool = False
    retrieved_memories: str | None