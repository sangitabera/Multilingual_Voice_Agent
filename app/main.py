import asyncio
import os

import streamlit as st

from speech.asr import SpeechRecognizer
from speech.tts import TextToSpeech
from llm.client import LLMClient
from config.languages import LANGUAGE_CONFIG


st.set_page_config(
    page_title="Multilingual Voice AI",
    page_icon="🌍",
    layout="centered",
)


st.title("🌍 Multilingual Voice AI")
st.write("Version 2 — Multilingual + Accent + Voice Selection")


@st.cache_resource
def load_asr():

    return SpeechRecognizer(
        model_size="small",
        device="cpu",
        compute_type="int8",
    )


@st.cache_resource
def load_llm():
    return LLMClient(model="gemma3:4b")


# Language selection
language_names = list(LANGUAGE_CONFIG.keys())
output_language = st.selectbox("🌍 Output Language", language_names,)


# Accent / Locale selection
locales = list(LANGUAGE_CONFIG[output_language]["locales"].keys())
selected_locale = st.selectbox("🗣️ Accent / Locale", locales,)


# Voice selection
voices = LANGUAGE_CONFIG[output_language]["locales"][selected_locale]
selected_voice = st.selectbox("🎙️ Voice", voices,)
st.divider()


# Audio input
audio = st.audio_input("🎙️ Record your message", sample_rate=16000,)

if audio:

    os.makedirs("audio", exist_ok=True)
    input_path = "audio/input.wav"
    output_path = "audio/response.mp3"


    # Save input audio
    with open(input_path, "wb") as f:
        f.write(audio.getbuffer())


    st.subheader("🎧 Your Audio")
    st.audio(input_path, format="audio/wav")

    
    # Speech Recognition
    with st.spinner("Understanding your speech..."):
        recognizer = load_asr()
        transcript, detected_language = (recognizer.transcribe(input_path))


    st.subheader("📝 Transcript")
    st.write(transcript)
    st.caption(
        f"Detected input language: "
        f"`{detected_language}`")


  
    # LLM
    with st.spinner(f"Generating {output_language} response..."):

        llm = load_llm()
        response = llm.generate(
            user_message=transcript,
            output_language=output_language,
        )


    st.subheader("🤖 AI Response")
    st.write(response)


    
    # TTS
    with st.spinner("Generating voice..."):
        tts = TextToSpeech()
        asyncio.run(
            tts.synthesize(
                text=response,
                voice=selected_voice,
                output_path=output_path,
            )
        )


    st.subheader("🔊 Voice Response")
    st.audio(output_path, format="audio/mp3")


    # Session information
    st.divider()
    st.subheader("📊 Conversation Configuration")

    st.write(f"Input language: `{detected_language}`")
    st.write(f"Output language: `{output_language}`")
    st.write(f"Accent / Locale: `{selected_locale}`")
    st.write(f"Voice: `{selected_voice}`")