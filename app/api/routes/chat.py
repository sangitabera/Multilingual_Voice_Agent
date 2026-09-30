from fastapi import APIRouter, Depends

from app.agent.service import VoiceAgent
from app.api.dependencies import get_voice_agent
from app.api.schemas.chat import ChatRequest, ChatResponse


router = APIRouter(
    prefix="/chat",
    tags=["Chat"],)


@router.post("", response_model=ChatResponse,)
async def chat(request: ChatRequest, agent: VoiceAgent = Depends(get_voice_agent),):

    result = await agent.process(
        user_message=request.message,
        output_language=request.output_language,
        input_language=None,
        selected_locale=request.selected_locale,
        selected_voice=request.selected_voice,
        thread_id=request.thread_id,
    )

    return ChatResponse(
        response=result["response"],
        thread_id=request.thread_id,
        input_language=None,
        output_language=request.output_language,
        selected_locale=request.selected_locale,
        selected_voice=request.selected_voice,
        memory_saved=result.get("memory", {},).get("saved", False,),
        retrieved_memories=result.get("retrieved_memories"),
    )