from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse

from app.api.deps import get_shorten_service
from app.schemas.url import CreateUrlRequest, CreateUrlResponse
from app.services.shorten import ShortenService

router = APIRouter()


@router.post("/", response_model=CreateUrlResponse, status_code=201)
async def create_short_url(
    body: CreateUrlRequest,
    service: ShortenService = Depends(get_shorten_service),
) -> CreateUrlResponse:
    url = str(body.url)
    short_id = await service.create(url)
    return CreateUrlResponse(short_id=short_id)


@router.get("/{short_id}")
async def redirect_to_url(
    short_id: str,
    service: ShortenService = Depends(get_shorten_service),
) -> RedirectResponse:
    url = await service.resolve(short_id)
    if url is None:
        raise HTTPException(status_code=404)
    return RedirectResponse(url=url, status_code=307)
