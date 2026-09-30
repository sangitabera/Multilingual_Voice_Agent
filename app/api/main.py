from contextlib import asynccontextmanager
from fastapi import FastAPI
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
    version = "3.8.1",
    lifespan = lifespan,
)

app.include_router(heath_router, prefix = "/api/v1", )
app.include_router(config_router, prefix = "/api/v1", )
app.include_router(chat_router, prefix = "/api/v1", )
app.include_router(voice_router, prefix = "/api/v1", )