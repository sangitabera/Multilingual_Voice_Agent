import edge_tts

class TextToSpeech:
    # def __init__(self, voice: str = 'en-US-AriaNeural'):
    #     self.voice = voice

    async def synthesize(self, text: str, voice: str, output_path: str):
        communicate = edge_tts.Communicate(text=text, voice = voice)
        await communicate.save(output_path)