from pydantic import BaseModel

class VoiceResponse(BaseModel):
    success: bool
    tread_id : str

    transcript: str
    input_language: str

    output_language: str
    selected_locale: str
    selected_voice: str

    response: str
    
    memory_saved: bool = False
    retrieved_memories: str | None