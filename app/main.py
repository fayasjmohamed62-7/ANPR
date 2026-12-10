
import time

from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, Request

from app.config import settings
from app.database import Base, engine
from app.models import event
from app.api import health, events, analytics, videos
from app.security.auth import verify_api_key
from app.utils.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    logger.info("Backend started")

    yield

    logger.info("Backend stopped")


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
    dependencies=[Depends(verify_api_key)]
)


@app.middleware("http")
async def monitor_requests(request: Request, call_next):

    start = time.perf_counter()

    try:
        response = await call_next(request)

    except Exception:
        logger.error("Request processing failed")
        raise

    duration = (time.perf_counter() - start) * 1000

    logger.info(
        "%s | Status: %s | %.2f ms",
        request.method,
        response.status_code,
        duration
    )

    response.headers["X-Process-Time-Ms"] = str(
        round(duration, 2)
    )

    return response


app.include_router(health.router)
app.include_router(events.router)
app.include_router(analytics.router)
app.include_router(videos.router)

from app.api import health, events, analytics, videos

@app.get("/")
def root():

    return {
        "project": settings.app_name,
        "version": settings.app_version,
        "status": "online"
    }
