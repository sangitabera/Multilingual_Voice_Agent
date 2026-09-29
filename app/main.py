import asyncio
import os
import uuid

import streamlit as st

from app.speech.asr import SpeechRecognizer
from app.speech.tts import TextToSpeech
from app.agent.service import VoiceAgent
from app.memory.service import MemoryService
from app.config.languages import LANGUAGE_CONFIG

from app.memory.conversations import (
    initialize_database,
    create_conversation,
    update_conversation,
    get_conversations,
)

from app.memory.database import initialize_memory_database

# PAGE CONFIG
st.set_page_config(
    page_title="Multilingual Voice AI",
    page_icon="🎙️",
    layout="wide",
)


# DATABASE INITIALIZATION
initialize_database()
initialize_memory_database()


# SESSION STATE
if "thread_id" not in st.session_state:

    st.session_state.thread_id = str(uuid.uuid4())
    create_conversation(st.session_state.thread_id)


if "conversation_count" not in st.session_state:
    st.session_state.conversation_count = 0


if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []


if "history_loaded" not in st.session_state:
    st.session_state.history_loaded = False

if "show_memories" not in st.session_state:
    st.session_state.show_memories = False


# CSS

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        opacity: 0.7;
        margin-bottom: 30px;
    }

    .conversation-box {
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 12px;
        border: 1px solid rgba(128,128,128,0.25);
    }

    .user-label {
        font-weight: 700;
    }

    .assistant-label {
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🎙️ Multilingual Voice AI</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="subtitle">
    Multilingual • Multi-locale • Multi-voice • Agentic AI • MCP
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# CACHED COMPONENTS
# ============================================================

@st.cache_resource
def get_asr():

    return SpeechRecognizer(
        model_size="small",
        device="cpu",
        compute_type="int8",
    )


@st.cache_resource
def get_agent():

    return VoiceAgent()


@st.cache_resource
def get_tts():

    return TextToSpeech()


@st.cache_resource
def get_memory_service():
    return MemoryService()


memory_service = get_memory_service()
asr = get_asr()
agent = get_agent()
tts = get_tts()



# ASYNC HELPER
def run_async(coroutine):
    """
    Execute an async function from Streamlit.
    """

    return asyncio.run(coroutine)



# LOAD HISTORICAL CONVERSATION
# ============================================================

def load_thread_history(thread_id):

    history = run_async(
        agent.get_conversation_history(
            thread_id
        )
    )

    st.session_state.conversation_history = history

    st.session_state.conversation_count = len(
        history
    )

    st.session_state.history_loaded = True


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ Controls")

    # --------------------------------------------------------
    # NEW CONVERSATION
    # --------------------------------------------------------

    if st.button("➕ New Conversation", use_container_width=True,):
        new_thread_id = str(uuid.uuid4())

        create_conversation(new_thread_id)

        st.session_state.thread_id = new_thread_id
        st.session_state.conversation_history = []
        st.session_state.conversation_count = 0
        st.session_state.history_loaded = True

        st.rerun()

    st.divider()


    # --------------------------------------------------------
    # PREVIOUS CONVERSATIONS
    # --------------------------------------------------------

    st.subheader("💬 Previous Conversations")
    conversations = get_conversations()


    if conversations:
        conversation_options = [
            {
                "label": (
                    f"{conversation['title']} "
                    f"({conversation['thread_id'][:8]})"
                ),
                "thread_id": conversation["thread_id"],
            }
            for conversation in conversations]


        current_index = 0

        for index, conversation in enumerate(conversation_options):
            if (conversation["thread_id"] == st.session_state.thread_id):
                current_index = index
                break


        selected_conversation = st.selectbox(
            "Select conversation",
            conversation_options,
            index=current_index,
            format_func=lambda x: x["label"],
        )


        selected_thread_id = (
            selected_conversation["thread_id"]
        )


        if st.button("📂 Resume Conversation", use_container_width=True,):
            st.session_state.thread_id = (selected_thread_id)

            # Load actual messages from LangGraph
            load_thread_history(selected_thread_id)

            st.rerun()


    else:
        st.info("No previous conversations found.")

    st.divider()

# ---------------------------------------------
    # st.sidebar.divider()
# ----------------------------------------------

    st.sidebar.subheader("🧠 Long-Term Memory")

    memory_count = memory_service.get_memory_count()
    st.sidebar.caption(f"Saved memories: {memory_count}")

    if st.sidebar.button( "View Memories", use_container_width=True,):
         st.session_state.show_memories = True



# --------------------------------------------------
    # OUTPUT CONFIGURATION
# --------------------------------------------------

    st.sidebar.divider()
    st.subheader("🌍 Voice Configuration")

    output_language = st.selectbox("Output Language", list(LANGUAGE_CONFIG.keys()),)
    locale_options = list(LANGUAGE_CONFIG[output_language]["locales"].keys())
    selected_locale = st.selectbox("Locale / Regional Variant", locale_options,)
    voice_options = LANGUAGE_CONFIG[output_language]["locales"][selected_locale]
    selected_voice = st.selectbox("Voice", voice_options,)
    st.divider()


    
    # CAPABILITIES
    st.subheader("🚀 Capabilities")

    st.write(
        """
        ✅ Speech-to-Text

        ✅ Automatic language detection

        ✅ Multilingual responses

        ✅ Locale selection

        ✅ Voice selection

        ✅ LangGraph orchestration

        ✅ MCP tools

        ✅ Persistent conversations

        ✅ SQLite checkpointing

        ✅ Conversation resume
        """
    )



# CURRENT CONFIGURATION

st.subheader("🎛️ Current Configuration")

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Language",
        output_language,
    )


with col2:

    st.metric(
        "Locale",
        selected_locale,
    )


with col3:

    st.metric(
        "Voice",
        selected_voice,
    )


with col4:

    st.metric(
        "Messages",
        st.session_state.conversation_count,
    )



# CONVERSATION HISTORY

st.divider()

st.subheader("💬 Conversation")


if st.session_state.conversation_history:
    for message in st.session_state.conversation_history:

        # USER
        
        user_message = message.get(
            "user",
            "",
        )

        if user_message:

            st.markdown(
                f"""
                <div class="conversation-box">

                <div class="user-label">
                🧑 You
                </div>

                <div>
                {user_message}
                </div>

                </div>
                """,
                unsafe_allow_html=True,
            )


        
        # ASSISTANT

        assistant_message = message.get(
            "assistant",
            "",
        )

        if assistant_message:
            st.markdown(
                f"""
                <div class="conversation-box">

                <div class="assistant-label">
                🤖 AI Assistant
                </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

            # Important:
            # st.write prevents model output from being
            # interpreted as HTML.

            st.write(assistant_message)

else:
    st.info("No messages in this conversation yet.")




# ============================================================
# MEMORY VIEW OR CONVERSATION VIEW
# ============================================================

if st.session_state.show_memories:
    # Header with a clean layout to return to chat
    m_col1, m_col2 = st.columns([4, 1])
    with m_col1:
        st.title("🧠 Long-Term Memory")
        st.write("These are the pieces of information the assistant has stored for future conversations.")
    with m_col2:
        if st.button("⬅️ Back to Chat", use_container_width=True):
            st.session_state.show_memories = False
            st.rerun()

    memories = memory_service.get_all_memories()

    if not memories:
        st.info("No long-term memories have been saved yet.")
    else:
        for memory in memories:
            with st.container(border=True):
                col1, col2 = st.columns([5, 1])

                with col1:
                    st.markdown(f"**{memory.content}**")
                    st.caption(
                        f"Type: {memory.memory_type}  |  "
                        f"Importance: {memory.importance}/5"
                    )

                with col2:
                    # Explicit conversion to integer protects SQLite query bounds
                    target_id = int(memory.id)
                    if st.button("Delete", key=f"delete_memory_{target_id}", use_container_width=True):
                        deleted = memory_service.delete_memory(target_id)
                        if deleted:
                            st.success("Memory deleted.")
                            st.rerun()


    st.divider()

    if memories:

        if st.button("🗑️ Clear All Memories", type="secondary",):
            st.session_state.confirm_memory_delete = True

    if st.session_state.get("confirm_memory_delete", False,):
        st.warning(
            "This will permanently delete all "
            "long-term memories.")

        col1, col2 = st.columns(2)

        with col1:

            if st.button("Yes, Delete Everything", type="primary", ):

                memory_service.clear_all_memories()
                st.session_state.confirm_memory_delete = False
                st.success("All long-term memories deleted.")
                st.rerun()

        with col2:

            if st.button("Cancel",):
                st.session_state.confirm_memory_delete = False
                st.rerun()

    if st.button("← Back to Assistant"):
        st.session_state.show_memories = False
        st.rerun()

    st.stop()


# ============================================================
# AUDIO INPUT
# ============================================================

st.divider()

st.subheader("🎙️ Speak to the Assistant")

audio_input = st.audio_input(
    "Record your message"
)


# ============================================================
# PROCESS AUDIO
# ============================================================

if audio_input:

    audio_path = os.path.join(
        "audio",
        "input.wav",
    )

    os.makedirs(
        "audio",
        exist_ok=True,
    )


    # --------------------------------------------------------
    # SAVE AUDIO
    # --------------------------------------------------------

    with open(audio_path, "wb",) as audio_file:
        audio_file.write(audio_input.getvalue())


    # --------------------------------------------------------
    # SPEECH TO TEXT
    # --------------------------------------------------------

    with st.spinner(
        "🎧 Transcribing..."
    ):

        user_text, detected_language = (
            asr.transcribe(
                audio_path
            )
        )


    if not user_text.strip():

        st.warning("I couldn't detect any speech.")
        st.stop()


    # --------------------------------------------------------
    # DISPLAY TRANSCRIPTION
    # --------------------------------------------------------

    st.subheader("📝 Transcription")
    st.write(user_text)

    st.caption(
        f"Detected input language: "
        f"{detected_language}"
    )


    # --------------------------------------------------------
    # AGENT
    # --------------------------------------------------------

    with st.spinner("🤖 Thinking..."):
        result = run_async(
            agent.process(
                user_message=user_text,
                output_language=output_language,
                input_language=detected_language,
                selected_locale=selected_locale,
                selected_voice=selected_voice,
                thread_id=st.session_state.thread_id,
            )
        )

    response = result.get("response", "",)


    # --------------------------------------------------------
    # UPDATE CONVERSATION
    # --------------------------------------------------------

    st.session_state.conversation_history.append(
        {
            "user": user_text,
            "assistant": response,})

    st.session_state.conversation_count += 1


    # --------------------------------------------------------
    # UPDATE CONVERSATION METADATA
    # --------------------------------------------------------

    if st.session_state.conversation_count == 1:
        title = user_text[:50]

        if len(user_text) > 50:
            title += "..."

        update_conversation(st.session_state.thread_id, title=title,)

    else:
        update_conversation(st.session_state.thread_id)



    # DISPLAY RESPONSE

    st.subheader("🤖 AI Response")
    st.write(response)

    
    # TEXT TO SPEECH

    response_audio_path = os.path.join("audio", "response.mp3",)
    with st.spinner("🔊 Generating voice..."):
        run_async(
            tts.synthesize(
                text=response,
                voice=selected_voice,
                output_path=response_audio_path,
            )
        )



    # AUDIO OUTPUT

    st.subheader("🔊 Voice Response")
    st.audio(response_audio_path, format="audio/mp3",)


    
    # EXECUTION DETAILS

    with st.expander("🔍 Execution Details"):
        st.write(
            {
                "Thread ID":
                    st.session_state.thread_id,

                "Input Language":
                    detected_language,

                "Output Language":
                    output_language,

                "Locale":
                    selected_locale,

                "Voice":
                    selected_voice,

                "LangGraph":
                    "Enabled",

                "MCP":
                    "Enabled",

                "Checkpoint Storage":
                    "SQLite",

                "Persistent History":
                    "Enabled",
            }
        )



# EXAMPLES

if not audio_input:

    st.divider()
    st.subheader("💡 Try asking")

    examples = [
        "What is 25 multiplied by 48?",
        "Now add 300 to that.",
        "What time is it?",
        "Count the words in this sentence.",
        "Explain artificial intelligence in Bengali.",
        "Explain RAG in Hindi.",
        "Translate my response into Indian English.",
    ]


    for example in examples:
        st.write(f"• {example}")
