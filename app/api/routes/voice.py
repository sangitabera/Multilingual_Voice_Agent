from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool

from app.agent.service import VoiceAgent
from app.api.dependencies import get_voice_agent, get_text_to_speech, get_speech_recognizer
from app.speech.asr import SpeechRecognizer
from app.speech.tts import TextToSpeech
from app.api.schemas.voice import VoiceResponse
from app.api.exceptions import AudioProcessingError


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

ALLOWED_EXTENSIONS = {
        ".wav",
        ".mp3",
        ".m4a",
        ".ogg",
        ".webm",
    }

MAX_AUDIO_SIZE = 10 * 1024 * 1024

@router.post("/process", response_model = VoiceResponse)
async def process_voice(
    audio: UploadFile = File(...),
    output_language: str = Form(...),
    selected_locale: str | None = Form(None),
    selected_voice: str | None = Form(None),
    thread_id: str = Form(...),
    agent: VoiceAgent = Depends(get_voice_agent),
    recognizer: SpeechRecognizer = Depends(get_speech_recognizer),
    tts: TextToSpeech = Depends(get_text_to_speech),
    ):

    if not audio.filename:
        raise HTTPException(status_code=400, detail="Audio file is required.",)

    extension = Path(audio.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=(
                "Unsupported audio format. "
                f"Allowed formats: {sorted(ALLOWED_EXTENSIONS)}"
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
            raise AudioProcessingError("Uploaded audio is empty.")
        if len(audio_bytes) > MAX_AUDIO_SIZE:
            raise AudioProcessingError("Audio file is too large."
                                       "Maximum size 10 MB.")

        input_path.write_bytes(audio_bytes)
        recognizer = SpeechRecognizer()

        transcript, input_language = await run_in_threadpool(recognizer.transcribe, str(input_path), )

        if not transcript.strip():
            raise AudioProcessingError("Could not detect speech in the audio.")

        result = await agent.process(
            user_message=transcript,
            output_language=output_language,
            input_language=input_language,
            selected_locale=selected_locale,
            selected_voice=selected_voice,
            thread_id=thread_id,
        )

        response_text = result["response"]
        voice = selected_voice or "en-US-AriaNeural"


        await tts.synthesize(
            text=response_text,
            voice=voice,
            output_path=str(output_path),
        )

        return VoiceResponse(
            success =  True,
            thread_id = thread_id,
            transcript =  transcript,
            input_language =  input_language,
            output_language = output_language,
            selected_locale = selected_locale,
            selected_voice = selected_voice,
            response = response_text,
            memory_saved = result.get("memory", {},).get("saved", False,),
            retrieved_memories = result.get("retrieved_memories"),
        )

    except AudioProcessingError:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500, detail=f"Voice processing failed: {str(exc)}",)

    finally:
        if input_path.exists():
            input_path.unlink()