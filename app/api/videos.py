
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock

from app.services.video_analysis import analyze_video


router = APIRouter(
    prefix="/videos",
    tags=["Video Analysis"]
)
router = APIRouter(
    prefix="/videos",
    tags=["Video Analysis"]
)

ALLOWED_FORMATS = {".mp4", ".avi", ".mov"}
MAX_SIZE = 25 * 1024 * 1024

processing_lock = Lock()


@router.post("/analyze")
def upload_video(file: UploadFile = File(...)):

    suffix = Path(file.filename or "").suffix.lower()

    if suffix not in ALLOWED_FORMATS:
        file.file.close()
        raise HTTPException(
            status_code=400,
            detail="Unsupported video format"
        )

    if not processing_lock.acquire(blocking=False):
        file.file.close()
        raise HTTPException(
            status_code=409,
            detail="Another video is being processed"
        )

    try:

        with TemporaryDirectory() as directory:

            destination = Path(directory) / f"video{suffix}"

            size = 0

            with destination.open("wb") as output:

                while True:

                    chunk = file.file.read(1024 * 1024)

                    if not chunk:
                        break

                    size += len(chunk)

                    if size > MAX_SIZE:
                        raise HTTPException(
                            status_code=413,
                            detail="Video exceeds 25 MB"
                        )

                    output.write(chunk)

            if size == 0:
                raise HTTPException(
                    status_code=400,
                    detail="Empty video file"
                )

            try:
                return analyze_video(destination)

            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail="Unable to decode video"
                )

    finally:

        file.file.close()
        processing_lock.release()
