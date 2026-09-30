from datetime import datetime, timezone
from fastapi import APIRouter
from app.api.schemas.common import HealthResponse

router = APIRouter(
    prefix = "/health",
    tags = ["Health"],
)


@router.get("", response_model = HealthResponse,)
async def heath_check():
    return HealthResponse(
        status = 'healthy',
        service = "multilingual-voice-ai",
        version = "3.8.1",
        timestamp = datetime.now(
            timezone.utc
        ).isoformat(),
    )