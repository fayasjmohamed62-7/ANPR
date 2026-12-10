import hmac

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

from app.config import settings


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(
    api_key: str = Depends(api_key_header)
):

    if not settings.api_key:
        raise HTTPException(
            status_code=503,
            detail="Authentication not configured"
        )

    if not api_key or not hmac.compare_digest(
        api_key.encode(),
        settings.api_key.encode()
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    return True