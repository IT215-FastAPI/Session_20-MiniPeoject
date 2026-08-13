from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.exceptions import register_exception_handlers
from app.routers import student


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="API Quan Ly Sinh Vien Theo Lop Hoc",
    description="Mini project: quan ly sinh vien, lop hoc voi FastAPI, SQLAlchemy, MySQL",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)

app.include_router(student.router)


@app.get("/health")
def health():
    return {"message": "API Quan Ly Sinh Vien dang hoat dong. Truy cap /docs de xem Swagger UI"}