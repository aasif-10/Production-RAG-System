from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.observablity import initialize as initialize_observability


@asynccontextmanager
async def lifespan(_app: FastAPI):
    initialize_observability()
    yield


app = FastAPI(title="Production RAG", lifespan=lifespan)


@app.get("/health")
def health_check():
    return {"status": "ok"}
