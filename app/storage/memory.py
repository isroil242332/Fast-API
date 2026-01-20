from app.storage.base import StorageProtocol


class InMemoryStorage(StorageProtocol):
    def __init__(self) -> None:
        self._data: dict[str, str] = {}

    async def get(self, short_id: str) -> str | None:
        return self._data.get(short_id)

    async def set(self, short_id: str, url: str) -> None:
        self._data[short_id] = url
