# from faster_whisper import WhisperModel

# class SpeechRecognizer:
#     def __init__(self, model_size: str = "small", device: str = "cpu", compute_type: str = 'int8'):
#         self.model = WhisperModel(model_size, device = device, compute_type = compute_type)

#     def transcribe(self, audio_path: str) -> tuple[str, str]:
#         segments, info = self.model.transcribe(audio_path, beam_size = 5)
#         text = " ".join(segment.text.strip() for segment in segments).strip()
#         return text, info.language


import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class SpeechRecognizer:

    def __init__(self, model: str = "whisper-large-v3-turbo"):

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is missing from environment variables")

        self.client = Groq(api_key=api_key)
        self.model = model


    def transcribe(self, audio_path: str) -> tuple[str, str]:

        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

        with open(audio_path, "rb") as audio:
            transcription = self.client.audio.transcriptions.create(
                file=audio,
                model=self.model,
                response_format="verbose_json"
            )

        text = transcription.text.strip()
        language = getattr(transcription, "language", "unknown")

        return text, language