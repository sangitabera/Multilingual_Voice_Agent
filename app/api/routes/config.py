from fastapi import APIRouter
from app.config.languages import LANGUAGE_CONFIG

router = APIRouter(
    prefix = "/config",
    tags = ['Configuration']
)

@router.get('/languages')
async def get_languages():
    return {"languages": LANGUAGE_CONFIG}