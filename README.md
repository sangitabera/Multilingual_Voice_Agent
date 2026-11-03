# 🌍 Multilingual Voice AI Agent

An AI-powered multilingual voice assistant that can understand spoken
input, detect the user's language, reason through an agentic workflow,
use external tools through MCP, maintain conversational memory, and
generate spoken responses in the user's selected language, locale, and
voice.

The project was developed incrementally, starting from a basic voice AI
workflow and gradually adding multilingual support, memory, agentic tool
calling, MCP integration, FastAPI, and Docker containerization.

------------------------------------------------------------------------

## 🚀 Project Overview

The goal of this project is to build a flexible voice AI agent capable
of handling multilingual conversations while maintaining context across
interactions.

A user can:

-   🎙️ Speak naturally using their microphone/audio input
-   🌍 Use different languages
-   🗣️ Select a preferred locale/accent
-   🔊 Select a voice for the generated response
-   🤖 Interact with an AI agent
-   🧠 Maintain conversation context
-   💾 Store and retrieve relevant long-term memories
-   🛠️ Allow the agent to call tools through MCP
-   🔢 Perform calculations using an MCP tool
-   📅 Retrieve date/time information using an MCP tool
-   🔤 Use utility tools such as word counting
-   ⚡ Access the system through a FastAPI backend
-   🐳 Run the application inside a Docker container

------------------------------------------------------------------------

# ✨ Key Features

## 🌍 Multilingual Support

The system is designed to support multiple languages instead of being
restricted to English.

The user can select:

``` text
Language
   ↓
Locale / Accent
   ↓
Voice
```

For example:

``` text
Language: English
Locale: Indian English
Voice: en-IN-NeerjaNeural
```

The architecture also allows the input and output languages to be
different. Example:

``` text
User speaks:
Bengali

AI understands:
Bengali

User selects:
English

AI generates:
English response
```

  ----------------
  \## TTS:
  Selected English
  voice 🎙️
  Speech-to-Text
  The project uses
  a Whisper-based
  speech
  recognition
  pipeline for
  converting
  spoken audio
  into text. The
  pipeline is:

  The
  transcription
  result is then
  passed to the AI
  agent.

  🔊
  Text-to-Speech
  After the agent
  generates the
  response, the
  response is
  converted back
  into speech.
  ----------------

## 🤖 Agentic AI Architecture

The project is not simply a request-response chatbot. The core workflow
is built around an agentic architecture.

``` bash
User Input
    ↓
Language / Speech Processing
    ↓
LangGraph Agent
    ↓
Understand Intent
    ↓
Determine Required Action
    ↓
 ┌───────────────┬───────────────┐
 ↓               ↓               ↓
Memory           MCP             LLM
 ↓               ↓               ↓
Retrieve       Tools          Reasoning
Context
 └───────────────┴───────────────┘
                 ↓
             Final Answer
                 ↓
                TTS
```

The agent can decide when a tool is required instead of manually calling
every tool from the application code.

## 🧩 MCP Tool Calling

Model Context Protocol (MCP) is integrated into the project for tool
calling.

The agent can interact with MCP tools such as: - Calculator

calculate(expression) Example:

``` text
User:
What is 25 multiplied by 48?

Agent:
Uses calculator tool

Result:
1200
```

Date/Time Tool The agent can retrieve the current date/time when
required. Word Count Tool The agent can calculate the number of words in
a supplied text.

## 🔧 MCP Architecture

The current implementation uses MCP for tool integration. Conceptually:

``` bash
                 LangGraph Agent
                       │
                       ▼
                  MCP Client
                       │
              ┌────────┼────────┐
              ↓        ↓        ↓
         Calculator  Date/Time  Word Count
              │        │        │
              └────────┼────────┘
                       ↓
                  Tool Result
                       ↓
                  AI Response
```

The MCP integration was intentionally introduced incrementally, starting
with utility tools.

## 🧠 Conversation Memory

The system supports both conversational context and long-term memory.
Short-Term Conversation Memory LangGraph checkpointing allows the agent
to maintain conversation state using a thread_id. Example: Conversation
A

thread_id: user-001 The conversation state remains associated with that
thread. Different threads remain isolated.

``` text
Thread A
 ├── Message 1
 ├── Message 2
 └── Message 3

Thread B
 ├── Message 1
 └── Message 2
```

## 💾 Long-Term Memory

The project also includes a long-term memory workflow. The system can:
Extract potentially useful information Store the memory Generate
embeddings Store the embedding in a vector database Retrieve
semantically relevant memories later Architecture:

``` bash
Conversation
     ↓
Memory Extraction
     ↓
Memory Storage
     ↓
Embedding
     ↓
Vector Database
     ↓
Semantic Retrieval
     ↓
Relevant Context
     ↓
Agent
```

## 🔎 Semantic Memory Retrieval

Instead of relying only on exact keyword matching, the system uses
embeddings to find semantically relevant memories. Example:

Earlier:

"I am learning Python and want to become an AI Engineer."

Later: "What career am I preparing for?"

The system can retrieve the relevant stored memory.

## 🧠 LangGraph

LangGraph is used to orchestrate the agent workflow. The agent can
coordinate:

``` text
Input
 ↓
Memory Retrieval
 ↓
LLM
 ↓
Tool Decision
 ↓
MCP Tool
 ↓
Tool Result
 ↓
LLM
 ↓
Final Response
```

This provides a stateful workflow rather than a simple linear chatbot
pipeline.

## ⚡ FastAPI Backend

FastAPI was introduced after the initial application development to
separate the AI backend from the user interface. Current API endpoints
include:

``` bash
GET  /api/v1/health
GET  /api/v1/config/languages
POST /api/v1/chat
POST /api/v1/voice/process
Health Endpoint
GET /api/v1/health
```

Used to verify whether the API is running. Example response:

``` bash
{
  "status": "healthy",
  "service": "multilingual-voice-ai",
  "version": "3.8.4",
  "timestamp": "..."
}
```

💬 Chat Endpoint

``` bash
POST /api/v1/chat
```

Example request:

``` bash
{
  "message": "What is 25 multiplied by 48?",
  "output_language": "English",
  "selected_locale": "Indian English",
  "selected_voice": "en-IN-NeerjaNeural",
  "thread_id": "demo-thread-001"
}
```

The request is validated using Pydantic models before being processed by
the agent.

## 🎙️ Voice Endpoint

``` bash
POST /api/v1/voice/process
```

The endpoint accepts an audio file and parameters such as:

-   Audio
-   Output Language
-   Locale
-   Voice
-   Thread ID

The processing pipeline is:

``` bash
Audio Upload
     ↓
FastAPI
     ↓
Speech Recognition
     ↓
Language Detection
     ↓
LangGraph Agent
     ↓
Memory / MCP / LLM
     ↓
Response Text
     ↓
Text-to-Speech
     ↓
Generated Audio
```

## 🛡️ API Validation

Pydantic models are used for request and response validation. For
example:

``` bash
class ChatRequest(BaseModel):

    message: str

    output_language: str

    selected_locale: str | None = None

    selected_voice: str | None = None

    thread_id: str
```

Validation is applied before the request reaches the AI workflow.

## ⚠️ Error Handling

The FastAPI layer includes centralized exception handling. The
application distinguishes between: - Invalid requests - Invalid audio -
Unsupported audio formats - Empty audio - Audio processing failures -
Agent processing failures - Unexpected server errors Example:

``` bash
{
  "success": false,
  "error": "Unsupported audio format."
}
```

## 🐳 Docker Containerization

The project has been containerized using Docker. The current Docker
implementation focuses on containerizing the application, not on a fully
productionized microservice architecture. The application can be built
and run inside a Docker container instead of requiring the complete
Python environment to be configured manually on the host.

``` bash
Docker Architecture — Current Version
              Docker Container
┌─────────────────────────────────────┐
│                                     │
│       Multilingual Voice AI         │
│                                     │
│   ┌───────────┐    ┌─────────────┐  │
│   │ FastAPI   │    │  Streamlit  │  │
│   │  Backend  │    │  Frontend   │  │
│   └─────┬─────┘    └─────────────┘  │
│         │                           │
│         ├── LangGraph               │
│         ├── MCP                     │
│         ├── Memory                  │
│         ├── Whisper                 │
│         └── TTS                     │
│                                     │
└─────────────────────────────────────┘
```

The current Docker implementation should be considered a containerized
development/project environment.

## ❗ Current Docker Scope

The following production architecture has not yet been implemented: - ❌
Redis - ❌ Redis-based caching - ❌ Redis rate limiting - ❌ Celery - ❌
RabbitMQ - ❌ Kubernetes - ❌ Nginx - ❌ Production monitoring - ❌
Distributed deployment - ❌ Independent production MCP service

These are future improvements rather than current project features.

## 🏗️ Current Technology Stack

-   AI / GenAI
-   Python
-   LangGraph
-   LangChain
-   Groq API (`ChatGroq`)
-   OpenAI-compatible chat completions via Groq
-   Agentic AI
-   Model Context Protocol (MCP)

#### Speech

-   Groq Whisper API (`whisper-large-v3-turbo`) for speech-to-text
-   Whisper / Faster-Whisper (depending on the configured
    implementation)
-   Text-to-Speech
-   Multilingual speech processing

#### Memory

-   LangGraph Checkpointing
-   SQLite
-   ChromaDB
-   Embeddings
-   Semantic Search

#### Backend

-   FastAPI
-   Pydantic
-   Uvicorn
-   REST APIs

#### Frontend

-   Streamlit

#### MCP

-   FastMCP
-   MCP Client
-   Tool Calling

#### Containerization

-   Docker

#### Development

-   Git
-   GitHub
-   Pytest
-   .env configuration

  ----------------
  \# 📁 Project
  Structure

  The exact
  structure can
  vary slightly
  depending on the
  implementation
  of the
  individual
  modules.
  ----------------

## 🔄 Complete System Workflow

``` bash
Voice Interaction
┌──────────────────┐
│      User        │
│   Speaks Audio   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   FastAPI /      │
│ Voice Endpoint   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│      ASR         │
│    Whisper       │
└────────┬─────────┘
         │
         ├── Transcript
         └── Language
                  │
                  ▼
        ┌──────────────────┐
        │    LangGraph     │
        │      Agent       │
        └────────┬─────────┘
                 │
        ┌────────┼─────────┐
        ▼        ▼         ▼
     Memory     MCP       LLM
        │        │         │
        └────────┼─────────┘
                 │
                 ▼
          Final Response
                 │
                 ▼
        ┌──────────────────┐
        │      TTS         │
        │ Selected Voice   │
        └────────┬─────────┘
                 │
                 ▼
          Generated Audio
                 │
                 ▼
               User
```

------------------------------------------------------------------------

## 🌐 Multilingual Workflow

The project separates:

-   Input Language
-   Output Language
-   Locale
-   Voice

This allows workflows such as:

``` text
Input:
Bengali

Output:
English

Locale:
Indian English

Voice:
en-IN-NeerjaNeural
or:
Input:
Hindi

Output:
English

Locale:
US English

Voice:
en-US-AriaNeural
```

## The architecture is designed so that additional languages and voices can be added through configuration rather than rewriting the entire application.

## 🛠️ Installation

1.  Clone the repository

``` bash
git clone <your-repository-url>
```

``` bash
cd multilingual-voice-ai
```

2.  Create a virtual environment

Windows

``` bash
python -m venv venv
```

``` bash
venv\Scripts\activate
```

Linux / macOS

``` bash
python3 -m venv venv
```

``` bash
source venv/bin/activate
```

3.  Install dependencies

``` bash
pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file in the project root and add the configuration
required by your local setup.

``` env
# Groq API — used by the conversational LLM and Whisper speech recognition
GROQ_API_KEY=your_groq_api_key

# Application configuration
API_BASE_URL=http://localhost:8000

# Embedding configuration (if used by your memory implementation)
EMBEDDING_MODEL=nomic-embed-text
```

**Model responsibilities**

-   `GROQ_MODEL` is used by the LangGraph conversational agent
    through `ChatGroq`.
-   `whisper-large-v3-turbo` is used by the Groq audio transcription API through
    `SpeechRecognizer`.
-   Do not use the Whisper model for chat completions. Whisper is an
    audio transcription model, not a conversational chat model.
-   If your code currently defines model names directly in Python,
    either keep those defaults or update the code to read the
    corresponding environment variables. The variable names above only
    take effect when the application reads them.

**Important security practices**

-   Never commit `.env` or expose your Groq API key.

-   Keep `.env` in `.gitignore`.

-   ## If a key has been exposed publicly, revoke it and create a new one.

## 🤖 Groq API Setup

The current conversational LLM and speech-to-text integrations use the
Groq API.

1.  Create an API key in the [Groq
    Console](https://console.groq.com/keys).

2.  Add the key to the project-root `.env` file:

    ``` env
    GROQ_API_KEY=your_groq_api_key
    ```

3.  Configure the chat and transcription model names in your
    application. The defaults used in the current implementation are:

    ``` env
    GROQ_MODEL=openai/gpt-oss-120b
    ```

4.  Ensure the application loads environment variables with
    `python-dotenv` before initializing the Groq clients.

**Important model distinction:** use a chat-compatible model such as
`openai/gpt-oss-120b` with `ChatGroq` for agent reasoning and tool
calling. Use `whisper-large-v3-turbo` only with Groq's audio
transcription endpoint for speech-to-text.

### Optional local embeddings with Ollama

If your memory/embedding implementation uses Ollama locally, install
Ollama and pull the embedding model configured by your application:

``` bash
ollama pull nomic-embed-text
```

Verify the installed models with:

``` bash
ollama list
```

Ollama is optional for the Groq chat and transcription integrations;
keep it only if your local embedding or other application components
depend on it.

### ▶️ Running the Project Locally

Start FastAPI

``` bash
uvicorn app.api.main:app --reload
```

API:

``` bash
http://localhost:8000
```

Swagger documentation:

``` bash
http://localhost:8000/docs
```

Start Streamlit

``` bash
streamlit run app/main.py
```

Then open:

``` bash
http://localhost:8501
```

### 🐳 Running with Docker

Build the Docker image:

``` bash
docker build -t multilingual-voice-ai .
```

Run:

``` bash
docker run \
  --env-file .env \
  -p 8000:8000 \
  multilingual-voice-ai
```

FastAPI will then be available at:

``` bash
http://localhost:8000
```

Swagger:

``` bash
http://localhost:8000/docs
```

### 🧪 Testing

Run: pytest For verbose output:

``` bash
pytest -v
```

Example API validation tests include: - ✓ Invalid request handling - ✓
Missing required fields - ✓ Empty messages - ✓ API validation - ✓ Voice
API validation ----

### 📊 API Summary

-   Method
-   Endpoint
-   Purpose

GET

``` bash
/api/v1/health
```

API health check GET

``` bash
/api/v1/config/languages
```

Retrieve language configuration POST

``` bash
/api/v1/chat
```

Text-based AI interaction POST

``` bash
/api/v1/voice/process
```

Audio → AI → Audio

## 🔐 Security Considerations

Current implementation includes basic validation such as: - Request
validation - Audio format validation - Audio size limitation - Exception
handling - Environment variable configuration - Temporary file cleanup

Future security improvements can include: - Authentication - JWT - API
keys - Rate limiting - CORS configuration - Request tracing - Advanced
input sanitization - Prompt-injection defenses - MCP tool authorization
--------------

### 🚧 Current Limitations

This is an evolving project. Current limitations include: - The Docker
implementation is focused on containerization rather than full
production orchestration. - Redis has not yet been integrated. -
Distributed caching has not yet been implemented. - Production rate
limiting has not yet been implemented. - Authentication has not yet been
added. - Streaming voice responses are not yet implemented. - MCP is
currently integrated as part of the agent/tool workflow rather than as a
fully independent production MCP service. - Monitoring and observability
are not yet implemented. ----------------

## 🎯 Learning Objectives

This project demonstrates practical implementation of: - Python - Async
programming - File handling - Application architecture - Error
handling - Environment configuration - AI / ML - Speech recognition -
Text-to-speech - Embeddings - Semantic search - LLM integration (Groq) -
Generative AI - LLM applications - Prompting - Agentic workflows - Tool
calling - Memory - RAG-style semantic retrieval - Agent Engineering -
LangGraph - State management - Checkpointing - Tool orchestration -
MCP - Backend Engineering - FastAPI - REST APIs - Pydantic - Dependency
injection - API validation - Exception handling - API testing - DevOps -
Docker - Environment configuration - Containerized application execution
---- \## 💡 Why This Project? Many voice AI projects stop at:

``` text
Speech → LLM → Speech
```

This project explores a more complete architecture:

``` text
Speech
 ↓
Language Detection
 ↓
Agentic Reasoning
 ↓
Memory
 ↓
MCP Tools
 ↓
LLM
 ↓
Multilingual Response
 ↓
Voice Selection
 ↓
Text-to-Speech
```

## The goal is to progressively evolve the application from a simple voice assistant into a more complete multilingual, memory-enabled, tool-using AI agent.

## 👩‍💻 Author

Sangita Bera B.Sc. Computer Science Student AI Engineer / NLP Engineer
Aspirant Areas of interest: - Artificial Intelligence - Generative AI -
Agentic AI - NLP - LLM Applications - AI Engineering - Backend
Engineering - MCP - LangGraph - FastAPI
-------------------------------------- \### ⭐ Project Highlights - 🌍
Multilingual Voice Interaction - 🎙️ Speech-to-Text - 🔊 Text-to-Speech -
🤖 Agentic AI - 🧠 LangGraph - 💾 Long-Term Memory - 🔎 Semantic Memory
Retrieval - 🛠️ MCP Tool Calling - ⚡ FastAPI - 🧪 API Testing - 🐳
Docker Containerization - 📌 Project Status

------------------------------------------------------------------------

### Current Status: Active Development

The project is being developed incrementally, with each version
introducing a specific AI-engineering or backend capability. The current
implementation includes the core multilingual voice agent, agentic
workflow, MCP tools, memory, FastAPI backend, and Docker
containerization. Production-scale infrastructure such as Redis,
distributed caching, rate limiting, independent MCP deployment,
monitoring, and real-time streaming is planned for future versions.
