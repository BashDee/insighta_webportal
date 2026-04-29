from urllib.parse import urlencode

from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from app.core.config import get_settings

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/github")
async def github_login() -> RedirectResponse:
    settings = get_settings()
    return RedirectResponse(url=f"{settings.backend_base_url.rstrip('/')}/auth/github", status_code=302)


@router.get("/github/callback")
async def github_callback(request: Request) -> RedirectResponse:
    settings = get_settings()
    query = request.url.query
    target = f"{settings.backend_base_url.rstrip('/')}/auth/github/callback"
    if query:
        target = f"{target}?{query}"
    return RedirectResponse(url=target, status_code=302)


@router.get("/logout")
async def logout_redirect() -> RedirectResponse:
    return RedirectResponse(url="/login", status_code=302)
