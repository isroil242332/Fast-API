from fastapi import Request

from app.services.shorten import ShortenService


def get_shorten_service(request: Request) -> ShortenService:
    return request.app.state.shorten_service
