import logging

from fastapi import FastAPI

from app.core.config import get_settings


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Report that the FastAPI process is running."""

    return {
        "status": "ok",
        "environment": settings.environment,
    }
