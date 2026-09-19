import asyncio
import os

import streamlit as st

from speech.asr import SpeechRecognizer
from speech.tts import TextToSpeech
from llm.client import LLMClient


st.set_page_config(page_title="Multilingual Voice AI", page_icon="🎙️",)
st.title("🎙️ Multilingual Voice AI")
st.write("Version 1 — Voice → LLM → Voice")


@st.cache_resource
def load_asr():
    return SpeechRecognizer(
        model_size="small",
        device="cpu",
        compute_type="int8",
    )


@st.cache_resource
def load_llm():
    return LLMClient(
        model="gemma3:4b"
    )


audio = st.audio_input(
    "Record your message",
    sample_rate=16000,
)


if audio:

    os.makedirs("audio", exist_ok=True)

    input_path = "audio/input.wav"
    output_path = "audio/response.mp3"

    with open(input_path, "wb") as f:
        f.write(audio.getbuffer())

    st.audio(input_path, format="audio/wav",)

    with st.spinner("Transcribing..."):

        recognizer = load_asr()
        transcript, language = recognizer.transcribe(input_path)


    st.subheader("📝 Transcript")
    st.write(transcript)
    st.caption(f"Detected language: `{language}`")

    with st.spinner("Thinking..."):
        llm = load_llm()
        response = llm.generate(transcript)


    st.subheader("🤖 AI Response")
    st.write(response)
    with st.spinner("Generating voice..."):

        tts = TextToSpeech(voice="en-US-AriaNeural")
        asyncio.run(tts.synthesize(response, output_path,))


    st.subheader("🔊 Voice Response")
    st.audio(output_path, format="audio/mp3",)