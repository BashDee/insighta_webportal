from datetime import UTC, datetime, timedelta
from typing import Any

import jwt

from app.core.config import get_settings


class TokenError(Exception):
    pass


def now_utc() -> datetime:
    return datetime.now(tz=UTC)


def create_token(payload: dict[str, Any], expires_delta: timedelta) -> str:
    settings = get_settings()
    issued_at = now_utc()
    exp = issued_at + expires_delta
    token_payload = {
        **payload,
        "iat": int(issued_at.timestamp()),
        "exp": int(exp.timestamp()),
    }
    return jwt.encode(token_payload, settings.session_secret_key, algorithm="HS256")


def decode_token(token: str) -> dict[str, Any]:
    settings = get_settings()
    try:
        return jwt.decode(token, settings.session_secret_key, algorithms=["HS256"])
    except jwt.PyJWTError as exc:
        raise TokenError("Invalid token") from exc
