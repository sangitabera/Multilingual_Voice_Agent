import asyncio
import edge_tts

async def main():
    text = "नमस्कार! माझे नाव संगीता आहे."
    voice = "mr-IN-AarohiNeural"

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice
    )

    await communicate.save("test_output.mp3")

    print("Audio generated successfully!")

asyncio.run(main())