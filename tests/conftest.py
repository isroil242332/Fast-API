from contextlib import asynccontextmanager

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.routes.urls import router
from app.services.shorten import ShortenService
from app.storage.memory import InMemoryStorage


@pytest.fixture
def app() -> FastAPI:
    storage = InMemoryStorage()
    service = ShortenService(storage)

    @asynccontextmanager
    async def lifespan(a: FastAPI):
        a.state.shorten_service = service
        yield

    app = FastAPI(title="URL Shortener", lifespan=lifespan)
    app.include_router(router)
    return app


@pytest.fixture
def client(app: FastAPI) -> TestClient:
    # TestClient автоматически запускает lifespan при первом запросе
    # Но для надежности можно явно установить состояние
    storage = InMemoryStorage()
    service = ShortenService(storage)
    app.state.shorten_service = service
    return TestClient(app)
