from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.urls import router
from app.services.shorten import ShortenService
from app.storage.memory import InMemoryStorage


@asynccontextmanager
async def lifespan(app: FastAPI):
    storage = InMemoryStorage()
    app.state.shorten_service = ShortenService(storage)
    yield


app = FastAPI(title="URL Shortener", lifespan=lifespan)
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    # добавь сюда адреса твоего фронтенда, если есть
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # какие origin-ы разрешаем
    allow_credentials=True,
    allow_methods=["*"],            # какие методы разрешаем (GET, POST, ...)
    allow_headers=["*"],            # какие заголовки разрешаем
)
app.include_router(router)
