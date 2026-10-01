from contextlib import asynccontextmanager
from fastapi import FastAPI, Request

from fastapi.responses import JSONResponse
from app.api.exceptions import VoiceAIException

from app.api.routes.health import router as heath_router
from app.api.routes.config import router as config_router
from app.api.routes.chat import router as chat_router
from app.api.routes.voice import router as voice_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Voice AI API Starting...")
    yield
    print("Voice AI API Shutting down...")


app = FastAPI(
    title = "Multilingual Voice AI API",
    description = (
        "Production-oriented multilingual and"
        "multi-accent voice AI backend."
    ),
    version = "3.8.4",
    lifespan = lifespan,
)


@app.exception_handler(VoiceAIException)
async def voice_ai_exception_handler(request: Request, exc: VoiceAIException):
    return JSONResponse(status_code = exc.status_code, content = {"success": False, "error": exc.message},)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print(f"unhandled exception on {request.method}"
          f"{request.url.path}: {exc}")
    return JSONResponse(status_code = 500, content = {"success": False, "error": "Internal server error."},)


app.include_router(heath_router, prefix = "/api/v1", )
app.include_router(config_router, prefix = "/api/v1", )
app.include_router(chat_router, prefix = "/api/v1", )
app.include_router(voice_router, prefix = "/api/v1", )