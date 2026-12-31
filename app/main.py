import logging
from time import perf_counter
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import get_settings
from app.models.base import Base
from app.db.session import engine
from app.core.logging import configure_logging


@asynccontextmanager
async def lifespan(_: FastAPI):
    from app.models.task import TaskORM
    from app.models.category import CategoryORM
    yield


configure_logging()
request_count = 0


settings = get_settings()
app = FastAPI()
logger = logging.getLogger("app.middleware")


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_originals,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

@app.middleware("http") # log_requests выполнится до и после обработки каждого HTTP-запроса
async def log_requests(request: Request, call_next) -> Response:
    started_at = perf_counter()
    global request_count
    request_count += 1  
    try: 
        response: Response = await call_next(request) # Работа самого эндпоинта
    except Exception:
        duration_ms = (perf_counter() - started_at) * 1000
        logger.exception(
            "Request %d failed: %s %s completed_in=%.2fms",
            request_count,
            request.method,
            request.url.path,
            duration_ms,
        )
        raise
    duration_ms = (perf_counter() - started_at) * 1000
    logger.info(
        "Request %d: %s %s -> %s (%.2f ms)",
        request_count,  
        request.method,
        request.url.path,
        response.status_code,
        duration_ms
    )
    return response


app.include_router(api_router)


