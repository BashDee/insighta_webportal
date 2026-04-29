from collections.abc import Mapping
from typing import Any

import httpx

from app.core.config import get_settings


class BackendClient:
    def __init__(self) -> None:
        self._settings = get_settings()

    @property
    def base_url(self) -> str:
        return self._settings.backend_base_url.rstrip("/")

    async def request_json(
        self,
        method: str,
        path: str,
        *,
        params: Mapping[str, Any] | None = None,
        json_body: Any | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> tuple[int, Any]:
        target_url = f"{self.base_url}{path}"
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.request(
                method=method,
                url=target_url,
                params=params,
                json=json_body,
                headers=headers,
            )

        try:
            return response.status_code, response.json()
        except ValueError:
            return response.status_code, {"detail": response.text}


backend_client = BackendClient()
