from datetime import datetime, timezone
from typing import Any, Optional

from fastapi import Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse


def build_response(
    request: Request,
    status_code: int,
    message: str,
    data: Any = None,
    error: Optional[str] = None,
) -> JSONResponse:
    body = {
        "statusCode": status_code,
        "message": message,
        "data": jsonable_encoder(data) if data is not None else data,
        "error": error,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "path": request.url.path,
    }
    return JSONResponse(status_code=status_code, content=body)
