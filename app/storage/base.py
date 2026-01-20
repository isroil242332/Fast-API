from typing import Protocol


class StorageProtocol(Protocol):
    async def get(self, short_id: str) -> str | None:
        ...

    async def set(self, short_id: str, url: str) -> None:
        ...
