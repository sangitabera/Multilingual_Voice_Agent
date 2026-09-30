from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile

from app.agent.service import VoiceAgent
from app.api.dependencies import get_voice_agent
from app.speech.asr import SpeechRecognizer
from app.speech.tts import TextToSpeech


router = APIRouter(
    prefix="/voice",
    tags=["Voice"],
)


UPLOAD_DIR = Path("audio/api_inputs")
OUTPUT_DIR = Path("audio/api_outputs")

UPLOAD_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


@router.post("/process")
async def process_voice(
    audio: UploadFile = File(...),
    output_language: str = Form(...),
    selected_locale: str | None = Form(None),
    selected_voice: str | None = Form(None),
    thread_id: str = Form(...),
    agent: VoiceAgent = Depends(get_voice_agent),):

    if not audio.filename:
        raise HTTPException(status_code=400, detail="Audio file is required.",)

    allowed_extensions = {
        ".wav",
        ".mp3",
        ".m4a",
        ".ogg",
        ".webm",
    }

    extension = Path(audio.filename).suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=(
                "Unsupported audio format. "
                f"Allowed formats: {sorted(allowed_extensions)}"
            ),
        )

    file_id = uuid4().hex

    input_path = (
        UPLOAD_DIR /
        f"{file_id}{extension}"
    )

    output_path = (
        OUTPUT_DIR /
        f"{file_id}.mp3"
    )

    try:

        audio_bytes = await audio.read()

        if not audio_bytes:
            raise HTTPException(status_code=400, detail="Uploaded audio is empty.",)

        input_path.write_bytes(audio_bytes)
        recognizer = SpeechRecognizer()

        transcript, input_language = (recognizer.transcribe(str(input_path)))

        if not transcript.strip():
            raise HTTPException(status_code=400, detail="Could not detect speech in the audio.",)

        result = await agent.process(
            user_message=transcript,
            output_language=output_language,
            input_language=input_language,
            selected_locale=selected_locale,
            selected_voice=selected_voice,
            thread_id=thread_id,
        )

        response_text = result["response"]

        if not selected_voice:
            selected_voice = "en-US-AriaNeural"

        tts = TextToSpeech()

        await tts.synthesize(
            text=response_text,
            voice=selected_voice,
            output_path=str(output_path),
        )

        return {
            "success": True,
            "thread_id": thread_id,
            "transcript": transcript,
            "input_language": input_language,
            "output_language": output_language,
            "selected_locale": selected_locale,
            "selected_voice": selected_voice,
            "response": response_text,
            "audio_file": str(output_path),
            "memory_saved": result.get("memory", {},).get("saved", False,),
            "retrieved_memories": result.get("retrieved_memories"),
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500, detail=f"Voice processing failed: {str(exc)}",)

    finally:
        if input_path.exists():
            input_path.unlink()