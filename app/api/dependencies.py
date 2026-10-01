from app.agent.service import VoiceAgent
from app.memory.service import MemoryService
from app.speech.asr import SpeechRecognizer
from app.speech.tts import TextToSpeech


_voice_agent = None
_memory_service = None
_speech_recognizer = None
_text_to_speech = None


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


def get_speech_recognizer() -> SpeechRecognizer:
    global _speech_recognizer
    if _speech_recognizer is None:
        _speech_recognizer = SpeechRecognizer()
    return _speech_recognizer


def get_text_to_speech() -> TextToSpeech:
    global _text_to_speech
    if _text_to_speech is None:
        _text_to_speech = TextToSpeech()
    return _text_to_speech