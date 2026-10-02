import os
import uuid
from typing import Any

import requests
import streamlit as st


# ============================================================
# CONFIGURATION
# ============================================================

DEFAULT_API_URL = "http://127.0.0.1:8000"

API_BASE_URL = st.sidebar.text_input(
    "Backend URL",
    value=os.getenv("BACKEND_URL", DEFAULT_API_URL),
    help="FastAPI backend base URL.",
).rstrip("/")


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Multilingual Voice AI",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .block-container {
        max-width: 1400px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .app-title {
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .app-subtitle {
        color: #8b949e;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    .status-card {
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(128, 128, 128, 0.25);
        margin-bottom: 1rem;
    }

    .metric-card {
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(128, 128, 128, 0.25);
        text-align: center;
    }

    .small-text {
        color: #8b949e;
        font-size: 0.85rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SESSION STATE
# ============================================================

if "thread_id" not in st.session_state:
    st.session_state.thread_id = f"streamlit-{uuid.uuid4().hex[:12]}"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "config" not in st.session_state:
    st.session_state.config = None

if "backend_online" not in st.session_state:
    st.session_state.backend_online = False

if "last_voice_response" not in st.session_state:
    st.session_state.last_voice_response = None


# ============================================================
# API HELPERS
# ============================================================

def api_url(path: str) -> str:
    """Build an API URL."""
    return f"{API_BASE_URL}{path}"


def api_get(
    path: str,
    timeout: int = 15,
) -> requests.Response:
    """GET request to FastAPI."""
    return requests.get(
        api_url(path),
        timeout=timeout,
    )


def api_post_json(
    path: str,
    payload: dict[str, Any],
    timeout: int = 120,
) -> requests.Response:
    """POST JSON request to FastAPI."""
    return requests.post(
        api_url(path),
        json=payload,
        timeout=timeout,
    )


def api_post_files(
    path: str,
    files: dict,
    data: dict,
    timeout: int = 180,
) -> requests.Response:
    """POST multipart/form-data request."""
    return requests.post(
        api_url(path),
        files=files,
        data=data,
        timeout=timeout,
    )


def parse_response(response: requests.Response) -> dict[str, Any]:
    """Safely parse FastAPI response JSON."""

    try:
        return response.json()
    except ValueError:
        return {
            "success": False,
            "error": response.text or "Invalid response from backend.",
        }


# ============================================================
# BACKEND HEALTH
# ============================================================

def check_backend() -> bool:
    """Check FastAPI availability."""

    try:
        response = api_get(
            "/api/v1/health",
            timeout=5,
        )

        return response.status_code < 500

    except requests.RequestException:
        return False


# ============================================================
# CONFIGURATION
# ============================================================

def load_backend_config() -> dict[str, Any] | None:
    """Load language/locale/voice configuration from backend."""

    try:
        response = api_get(
            "/api/v1/config",
            timeout=10,
        )

        if response.status_code != 200:
            return None

        return parse_response(response)

    except requests.RequestException:
        return None


def extract_languages(config: dict[str, Any] | None) -> list[str]:

    if not config:
        return [
            "English",
            "Hindi",
            "Bengali",
            "Marathi",
            "Tamil",
        ]

    # Support several reasonable API response structures.
    languages = config.get("languages")

    if isinstance(languages, list):
        return languages

    if isinstance(languages, dict):
        return list(languages.keys())

    return [
        "English",
        "Hindi",
        "Bengali",
        "Marathi",
        "Tamil",
    ]


def extract_locales(
    config: dict[str, Any] | None,
    language: str,
) -> list[str]:

    if not config:
        return [f"{language}-India"]

    locales = config.get("locales")

    if isinstance(locales, dict):
        values = locales.get(language)

        if isinstance(values, list):
            return values

    if isinstance(locales, list):
        return locales

    return [f"{language}-India"]


def extract_voices(
    config: dict[str, Any] | None,
    language: str,
    locale: str,
) -> list[str]:

    if not config:
        fallback = {
            "English": ["en-US-AriaNeural", "en-US-GuyNeural"],
            "Hindi": ["hi-IN-SwaraNeural", "hi-IN-MadhurNeural"],
            "Bengali": ["bn-IN-TanishaaNeural"],
            "Marathi": ["mr-IN-AarohiNeural"],
            "Tamil": ["ta-IN-PallaviNeural"],
        }

        return fallback.get(
            language,
            ["en-US-AriaNeural"],
        )

    voices = config.get("voices")

    if isinstance(voices, dict):

        # Example:
        # voices["Tamil"]["Tamil-India"]

        language_data = voices.get(language)

        if isinstance(language_data, dict):
            locale_data = language_data.get(locale)

            if isinstance(locale_data, list):
                return locale_data

            if isinstance(locale_data, str):
                return [locale_data]

            flattened = []

            for value in language_data.values():

                if isinstance(value, list):
                    flattened.extend(value)

            if flattened:
                return flattened

        if isinstance(language_data, list):
            return language_data

    return ["en-US-AriaNeural"]


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🎙️ Multilingual Voice AI")

    st.caption(
        "Independent Streamlit client for the FastAPI backend."
    )

    st.divider()

    # --------------------------------------------------------
    # Backend status
    # --------------------------------------------------------

    if st.button(
        "🔄 Check Backend",
        use_container_width=True,
    ):
        st.session_state.backend_online = check_backend()

        if st.session_state.backend_online:
            st.success("Backend is online")
        else:
            st.error("Backend is unavailable")

    if st.session_state.backend_online:
        st.success("🟢 FastAPI Connected")
    else:
        st.warning("🟡 Backend status unknown")

    st.divider()

    # --------------------------------------------------------
    # Load configuration
    # --------------------------------------------------------

    if st.session_state.config is None:

        config = load_backend_config()

        if config:
            st.session_state.config = config

    config = st.session_state.config

    languages = extract_languages(config)

    # --------------------------------------------------------
    # Language
    # --------------------------------------------------------

    selected_language = st.selectbox(
        "🌐 Output Language",
        languages,
        index=0,
    )

    locales = extract_locales(
        config,
        selected_language,
    )

    selected_locale = st.selectbox(
        "📍 Locale / Regional Variant",
        locales,
        index=0,
    )

    voices = extract_voices(
        config,
        selected_language,
        selected_locale,
    )

    selected_voice = st.selectbox(
        "🔊 Voice",
        voices,
        index=0,
    )

    st.divider()

    # --------------------------------------------------------
    # Conversation
    # --------------------------------------------------------

    st.markdown("### 💬 Conversation")

    st.caption(
        f"Thread: `{st.session_state.thread_id}`"
    )

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True,
    ):

        st.session_state.messages = []
        st.session_state.thread_id = (
            f"streamlit-{uuid.uuid4().hex[:12]}"
        )

        st.rerun()

    st.divider()

    # --------------------------------------------------------
    # API information
    # --------------------------------------------------------

    with st.expander("⚙️ API Information"):

        st.code(
            f"""
Backend:
{API_BASE_URL}

Health:
GET /api/v1/health

Config:
GET /api/v1/config

Chat:
POST /api/v1/chat

Voice:
POST /api/v1/voice/process
""",
            language="text",
        )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="app-title">🎙️ Multilingual Voice AI</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="app-subtitle">'
    "Multilingual conversational AI powered by a FastAPI backend"
    "</div>",
    unsafe_allow_html=True,
)


# ============================================================
# TOP METRICS
# ============================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Output Language",
        selected_language,
    )

with col2:
    st.metric(
        "Locale",
        selected_locale,
    )

with col3:
    st.metric(
        "Voice",
        selected_voice.split("-")[-1]
        if selected_voice
        else "Default",
    )

with col4:
    st.metric(
        "Messages",
        len(st.session_state.messages),
    )


st.divider()


# ============================================================
# TABS
# ============================================================

chat_tab, voice_tab, memory_tab, system_tab = st.tabs(
    [
        "💬 Chat",
        "🎙️ Voice",
        "🧠 Memory",
        "⚙️ System",
    ]
)


# ============================================================
# CHAT TAB
# ============================================================

with chat_tab:

    st.subheader("Text Conversation")

    # --------------------------------------------------------
    # Render history
    # --------------------------------------------------------

    for message in st.session_state.messages:

        role = message["role"]
        content = message["content"]

        with st.chat_message(role):

            st.markdown(content)

            metadata = message.get("metadata")

            if metadata:

                with st.expander("Response Details"):

                    st.json(metadata)

    # --------------------------------------------------------
    # Chat input
    # --------------------------------------------------------

    user_message = st.chat_input(
        "Type your message..."
    )

    if user_message:

        # ----------------------------------------------
        # User message
        # ----------------------------------------------

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        with st.chat_message("user"):
            st.markdown(user_message)

        # ----------------------------------------------
        # Backend request
        # ----------------------------------------------

        payload = {
            "message": user_message,
            "output_language": selected_language,
            "selected_locale": selected_locale,
            "selected_voice": selected_voice,
            "thread_id": st.session_state.thread_id,
        }

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    response = api_post_json(
                        "/api/v1/chat",
                        payload,
                    )

                    data = parse_response(response)

                    if response.status_code >= 400:

                        error_message = data.get(
                            "error",
                            "Chat request failed.",
                        )

                        st.error(error_message)

                    else:

                        assistant_response = data.get(
                            "response",
                            "No response received.",
                        )

                        st.markdown(
                            assistant_response
                        )

                        metadata = {
                            "input_language": data.get(
                                "input_language"
                            ),
                            "output_language": data.get(
                                "output_language"
                            ),
                            "selected_locale": data.get(
                                "selected_locale"
                            ),
                            "selected_voice": data.get(
                                "selected_voice"
                            ),
                            "memory_saved": data.get(
                                "memory_saved"
                            ),
                            "retrieved_memories": data.get(
                                "retrieved_memories"
                            ),
                        }

                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": assistant_response,
                                "metadata": metadata,
                            }
                        )

                except requests.Timeout:

                    st.error(
                        "The backend took too long to respond."
                    )

                except requests.ConnectionError:

                    st.error(
                        "Cannot connect to the FastAPI backend."
                    )

                except requests.RequestException as exc:

                    st.error(
                        f"Backend request failed: {exc}"
                    )


# ============================================================
# VOICE TAB
# ============================================================

with voice_tab:

    st.subheader("🎙️ Voice Conversation")

    st.caption(
        "Record audio and send it directly to the FastAPI voice endpoint."
    )

    # --------------------------------------------------------
    # Audio input
    # --------------------------------------------------------

    audio_value = st.audio_input(
        "Record your message",
    )

    if audio_value:

        st.audio(
            audio_value,
            format="audio/wav",
        )

        if st.button(
            "🚀 Send Voice Message",
            type="primary",
            use_container_width=True,
        ):

            with st.spinner("🎧 Processing voice..."):

                try:

                    # ------------------------------------------------
                    # Prepare uploaded audio
                    # ------------------------------------------------

                    audio_bytes = audio_value.getvalue()

                    files = {
                        "audio": (
                            "voice_input.wav",
                            audio_bytes,
                            "audio/wav",
                        )
                    }

                    # ------------------------------------------------
                    # Voice configuration
                    # ------------------------------------------------

                    form_data = {
                        "output_language": selected_language,
                        "selected_locale": selected_locale,
                        "selected_voice": selected_voice,
                        "thread_id": st.session_state.thread_id,
                    }

                    # ------------------------------------------------
                    # Send request to FastAPI
                    # ------------------------------------------------

                    response = api_post_files(
                        "/api/v1/voice/process",
                        files=files,
                        data=form_data,
                    )

                    data = parse_response(response)

                    # ------------------------------------------------
                    # Handle API error
                    # ------------------------------------------------

                    if response.status_code >= 400:

                        st.error(
                            data.get(
                                "error",
                                "Voice processing failed.",
                            )
                        )

                    else:

                        # ------------------------------------------------
                        # Success
                        # ------------------------------------------------

                        st.success(
                            "Voice request processed successfully."
                        )

                        transcript = data.get("transcript")
                        assistant_response = data.get("response")

                        # ------------------------------------------------
                        # Transcript
                        # ------------------------------------------------

                        if transcript:

                            st.markdown(
                                "### 📝 Transcript"
                            )

                            st.info(transcript)

                        # ------------------------------------------------
                        # AI Response
                        # ------------------------------------------------

                        if assistant_response:

                            st.markdown(
                                "### 🤖 Response"
                            )

                            st.markdown(
                                assistant_response
                            )

                        # ------------------------------------------------
                        # Response metadata
                        # ------------------------------------------------

                        metadata = {
                            "input_language": data.get(
                                "input_language"
                            ),
                            "output_language": data.get(
                                "output_language"
                            ),
                            "selected_locale": data.get(
                                "selected_locale"
                            ),
                            "selected_voice": data.get(
                                "selected_voice"
                            ),
                            "memory_saved": data.get(
                                "memory_saved"
                            ),
                            "retrieved_memories": data.get(
                                "retrieved_memories"
                            ),
                        }

                        with st.expander(
                            "🔎 Voice Response Details"
                        ):
                            st.json(metadata)

                        # ------------------------------------------------
                        # Store conversation
                        # ------------------------------------------------

                        if transcript:

                            st.session_state.messages.append(
                                {
                                    "role": "user",
                                    "content": transcript,
                                }
                            )

                        if assistant_response:

                            st.session_state.messages.append(
                                {
                                    "role": "assistant",
                                    "content": assistant_response,
                                    "metadata": metadata,
                                }
                            )

                        # ------------------------------------------------
                        # Generated audio
                        # ------------------------------------------------

                        audio_url = data.get("audio_url")

                        if not audio_url:

                            st.warning(
                                "The backend did not return an audio URL."
                            )

                        else:

                            st.markdown(
                                "### 🔊 Generated Audio"
                            )

                            # Backend normally returns a relative URL:
                            # /api/v1/voice/audio/{file_id}

                            if audio_url.startswith(
                                ("http://", "https://")
                            ):
                                full_audio_url = audio_url

                            else:
                                full_audio_url = (
                                    f"{API_BASE_URL}{audio_url}"
                                )

                            # --------------------------------------------
                            # Download generated audio
                            # --------------------------------------------

                            try:

                                audio_response = requests.get(
                                    full_audio_url,
                                    timeout=30,
                                )

                                audio_response.raise_for_status()

                                st.audio(
                                    audio_response.content,
                                    format="audio/mp3",
                                )

                            except requests.RequestException as exc:

                                st.error(
                                    f"Could not retrieve generated audio: "
                                    f"{exc}"
                                )

                # --------------------------------------------------------
                # API / connection errors
                # --------------------------------------------------------

                except requests.Timeout:

                    st.error(
                        "Voice processing timed out."
                    )

                except requests.ConnectionError:

                    st.error(
                        "Cannot connect to the FastAPI backend."
                    )

                except requests.RequestException as exc:

                    st.error(
                        f"Voice request failed: {exc}"
                    )

                except Exception as exc:

                    st.error(
                        f"Unexpected error: {exc}"
                    )


# ============================================================
# MEMORY TAB
# ============================================================

with memory_tab:

    st.subheader("🧠 Conversation Memory")

    if not st.session_state.messages:

        st.info(
            "No conversation memory in this frontend session yet."
        )

    else:

        st.metric(
            "Messages in session",
            len(st.session_state.messages),
        )

        for index, message in enumerate(
            st.session_state.messages,
            start=1,
        ):

            role = message["role"]

            label = (
                "👤 User"
                if role == "user"
                else "🤖 Assistant"
            )

            with st.expander(
                f"{index}. {label}"
            ):

                st.write(
                    message["content"]
                )

                metadata = message.get(
                    "metadata"
                )

                if metadata:

                    st.json(metadata)


# ============================================================
# SYSTEM TAB
# ============================================================

with system_tab:

    st.subheader("⚙️ System Information")

    # --------------------------------------------------------
    # Backend status
    # --------------------------------------------------------

    try:

        health_response = api_get(
            "/api/v1/health",
            timeout=5,
        )

        if health_response.ok:

            st.success(
                "🟢 FastAPI backend is reachable."
            )

            try:
                health_data = health_response.json()

                st.json(health_data)

            except ValueError:

                st.code(
                    health_response.text
                )

        else:

            st.error(
                f"Backend returned HTTP "
                f"{health_response.status_code}"
            )

    except requests.RequestException as exc:

        st.error(
            f"Backend unavailable: {exc}"
        )

    st.divider()

    # --------------------------------------------------------
    # Current configuration
    # --------------------------------------------------------

    st.markdown("### Current Voice Configuration")

    st.json(
        {
            "output_language": selected_language,
            "selected_locale": selected_locale,
            "selected_voice": selected_voice,
            "thread_id": st.session_state.thread_id,
            "backend": API_BASE_URL,
        }
    )

    # --------------------------------------------------------
    # Backend config
    # --------------------------------------------------------

    if config:

        st.markdown("### Backend Configuration")

        with st.expander(
            "View API configuration"
        ):

            st.json(config)
