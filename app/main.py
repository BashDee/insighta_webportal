from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api import auth, proxy, web
from app.core.config import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name, debug=settings.app_debug)

app.mount("/static", StaticFiles(directory="web/static"), name="static")

app.include_router(web.router)
app.include_router(auth.router)
app.include_router(proxy.router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
