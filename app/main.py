from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.observability import initialize as initialize_observability


@asynccontextmanager
async def lifespan(_app: FastAPI):
    initialize_observability()
    yield


app = FastAPI(title="Production RAG", lifespan=lifespan)
app.include_router(health_router)
