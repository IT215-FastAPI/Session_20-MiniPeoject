from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.response_utils import build_response


class AppException(Exception):
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message


class NotFoundException(AppException):
    def __init__(self, message: str = "Khong tim thay du lieu"):
        super().__init__(status_code=404, message=message)


class ConflictException(AppException):
    def __init__(self, message: str = "Du lieu bi trung"):
        super().__init__(status_code=409, message=message)


class BusinessException(AppException):
    def __init__(self, message: str = "Yeu cau khong hop le"):
        super().__init__(status_code=400, message=message)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return build_response(
            request=request,
            status_code=exc.status_code,
            message=exc.message,
            data=None,
            error=exc.message,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ):
        return build_response(
            request=request,
            status_code=422,
            message="Du lieu dau vao khong hop le",
            data=None,
            error=exc.errors(),
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return build_response(
            request=request,
            status_code=exc.status_code,
            message=str(exc.detail),
            data=None,
            error=str(exc.detail),
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return build_response(
            request=request,
            status_code=500,
            message="Da xay ra loi he thong",
            data=None,
            error=str(exc),
        )
