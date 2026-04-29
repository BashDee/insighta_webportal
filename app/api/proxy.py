from typing import Any

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from app.services.backend_client import backend_client

router = APIRouter(tags=["proxy"])
CLASSIFY_PATH = "/api/classify"
PROFILES_PATH = "/api/profiles"


def _forward_headers(request: Request) -> dict[str, str]:
    headers: dict[str, str] = {}
    for key in ("authorization", "cookie", "x-csrf-token"):
        value = request.headers.get(key)
        if value:
            headers[key] = value
    return headers


@router.get("/api/classify")
async def classify_proxy(request: Request) -> JSONResponse:
    status_code, payload = await backend_client.request_json(
        "GET",
        CLASSIFY_PATH,
        params=request.query_params,
        headers=_forward_headers(request),
    )
    return JSONResponse(status_code=status_code, content=payload)


@router.get("/api/profiles")
async def profiles_list_proxy(request: Request) -> JSONResponse:
    status_code, payload = await backend_client.request_json(
        "GET",
        PROFILES_PATH,
        params=request.query_params,
        headers=_forward_headers(request),
    )
    return JSONResponse(status_code=status_code, content=payload)


@router.post("/api/profiles")
async def profiles_create_proxy(request: Request) -> JSONResponse:
    payload: Any
    try:
        payload = await request.json()
    except ValueError:
        payload = dict(await request.form())

    status_code, response_payload = await backend_client.request_json(
        "POST",
        PROFILES_PATH,
        json_body=payload,
        headers=_forward_headers(request),
    )
    return JSONResponse(status_code=status_code, content=response_payload)


@router.delete("/api/profiles")
async def profiles_delete_proxy(request: Request) -> JSONResponse:
    payload: Any
    try:
        payload = await request.json()
    except ValueError:
        payload = None

    status_code, response_payload = await backend_client.request_json(
        "DELETE",
        PROFILES_PATH,
        params=request.query_params,
        json_body=payload,
        headers=_forward_headers(request),
    )
    return JSONResponse(status_code=status_code, content=response_payload)
