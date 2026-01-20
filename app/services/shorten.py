import secrets
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.storage.base import StorageProtocol


class ShortenService:
    def __init__(self, storage: "StorageProtocol") -> None:
        self._storage = storage

    async def create(self, url: str) -> str:
        short_id = secrets.token_urlsafe(6)
        await self._storage.set(short_id, url)
        return short_id

    async def resolve(self, short_id: str) -> str | None:
        return await self._storage.get(short_id)
