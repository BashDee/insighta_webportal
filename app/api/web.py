from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.core.csrf import generate_csrf_token

templates = Jinja2Templates(directory="web/templates")
router = APIRouter(tags=["web"])


@router.get("/")
async def index(request: Request):
    return RedirectResponse(url="/login", status_code=302)


@router.get("/login")
async def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={"csrf_token": generate_csrf_token()},
    )


@router.get("/dashboard")
async def dashboard_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"csrf_token": generate_csrf_token()},
    )


@router.get("/profiles")
async def profiles_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="profiles.html",
        context={"csrf_token": generate_csrf_token()},
    )


@router.get("/profiles/{profile_id}")
async def profile_detail_page(
    profile_id: str,
    request: Request,
):
    return templates.TemplateResponse(
        request=request,
        name="profile_detail.html",
        context={"profile_id": profile_id, "csrf_token": generate_csrf_token()},
    )


@router.get("/search")
async def search_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="search.html",
        context={"csrf_token": generate_csrf_token()},
    )


@router.get("/account")
async def account_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="account.html",
        context={"csrf_token": generate_csrf_token()},
    )
