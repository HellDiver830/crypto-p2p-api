from fastapi import FastAPI

from app.core.config import settings
from app.api.v1 import auth, networks, wallet, p2p

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
)

app.include_router(auth.router, prefix=f"{settings.api_v1_prefix}/auth", tags=["auth"])
app.include_router(networks.router, prefix=settings.api_v1_prefix, tags=["networks"])
app.include_router(wallet.router, prefix=settings.api_v1_prefix, tags=["wallet"])
app.include_router(p2p.router, prefix=f"{settings.api_v1_prefix}/p2p", tags=["p2p"])
