import secrets
import logging
from typing import Optional, Dict, Any

import httpx
from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from app.core.config import get_settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["auth"])


# -------------------------
# Helpers
# -------------------------

async def fetch_json(
    url: str,
    timeout: int = 10,
) -> Optional[Dict[str, Any]]:
    """Fetch JSON from backend safely."""
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(url, follow_redirects=False)

        if response.status_code != 200:
            logger.error(f"Non-200 response from backend: {response.status_code}")
            return None

        return response.json()

    except ValueError:
        logger.error("Invalid JSON response from backend")
    except httpx.RequestError as e:
        logger.error(f"HTTP request failed: {e}")

    return None


async def validate_access_token(token: str, backend_base: str) -> bool:
    """Validate token using backend /me endpoint."""
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(
                f"{backend_base}/auth/me",  # ✅ fixed endpoint
                headers={"Authorization": f"Bearer {token}"},
            )
        return resp.status_code == 200
    except Exception as e:
        logger.warning(f"Token validation failed: {e}")
        return False


def build_redirect(url: str) -> RedirectResponse:
    return RedirectResponse(url=url, status_code=302)


def set_auth_cookies(response: RedirectResponse, access: str, refresh: str, settings):
    """Attach auth cookies to response."""
    cookie_kwargs = dict(
        httponly=True,
        secure=settings.secure_cookies,
        samesite=settings.same_site,
        path="/",
    )

    response.set_cookie(
        key="access_token",
        value=access,
        max_age=60 * 15,
        **cookie_kwargs,
    )

    response.set_cookie(
        key="refresh_token",
        value=refresh,
        max_age=60 * 60 * 24 * 7,
        **cookie_kwargs,
    )


# -------------------------
# Routes
# -------------------------

@router.get("/github")
async def github_login(request: Request) -> RedirectResponse:
    settings = get_settings()
    backend_base = settings.backend_base_url.rstrip("/")

    access_token: Optional[str] = request.cookies.get("access_token")

    # ✅ Proper validation instead of blind trust
    if access_token and await validate_access_token(access_token, backend_base):
        return build_redirect("/dashboard")

    # Generate CSRF state
    state = secrets.token_urlsafe(32)

    response = build_redirect(f"{backend_base}/auth/github?state={state}")

    response.set_cookie(
        key="oauth_state",
        value=state,
        httponly=True,
        secure=settings.secure_cookies,
        samesite="lax",
        max_age=300,
        path="/",
    )

    return response


@router.get("/github/callback")
async def github_callback(request: Request) -> RedirectResponse:
    settings = get_settings()
    backend_base = settings.backend_base_url.rstrip("/")

    # -------------------------
    # Validate state
    # -------------------------
    state_cookie = request.cookies.get("oauth_state")
    state_query = request.query_params.get("state")

    if not state_cookie or state_cookie != state_query:
        logger.warning("OAuth state mismatch")
        return build_redirect("/login?error=invalid_state")

    # -------------------------
    # Forward request to backend
    # -------------------------
    target = f"{backend_base}/auth/github/callback"
    if request.url.query:
        target = f"{target}?{request.url.query}"

    data = await fetch_json(target)

    if not data or data.get("status") != "success":
        logger.error(f"OAuth failed. Response: {data}")
        return build_redirect("/login?error=auth_failed")

    tokens = data.get("data") or {}
    access_token = tokens.get("access_token")
    refresh_token = tokens.get("refresh_token")

    if not access_token or not refresh_token:
        logger.error("Missing tokens in backend response")
        return build_redirect("/login?error=missing_tokens")

    # -------------------------
    # Success → set cookies + redirect
    # -------------------------
    response = build_redirect("/dashboard")

    set_auth_cookies(response, access_token, refresh_token, settings)

    # cleanup
    response.delete_cookie("oauth_state", path="/")

    return response


@router.get("/logout")
async def logout_redirect() -> RedirectResponse:
    response = build_redirect("/login")

    for cookie in ("access_token", "refresh_token", "oauth_state"):
        response.delete_cookie(cookie, path="/")

    return response