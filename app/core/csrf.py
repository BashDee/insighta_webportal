import secrets

from app.core.config import get_settings


def generate_csrf_token() -> str:
    settings = get_settings()
    return secrets.token_urlsafe(settings.csrf_token_length)
