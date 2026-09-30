from pydantic import BaseModel, Field


class ChatRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="User's message.",
    )

    output_language: str = Field(
        ...,
        min_length=2,
        max_length=50,
        description="Requested response language.",
    )

    selected_locale: str | None = Field(
        default=None,
        max_length=50,
        description="Requested regional locale.",
    )

    selected_voice: str | None = Field(
        default=None,
        max_length=100,
        description="Requested TTS voice.",
    )

    thread_id: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Conversation thread identifier.",
    )


class ChatResponse(BaseModel):

    response: str

    thread_id: str

    input_language: str | None = None

    output_language: str

    selected_locale: str | None = None

    selected_voice: str | None = None

    memory_saved: bool = False

    retrieved_memories: str | None = None
