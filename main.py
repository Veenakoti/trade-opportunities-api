from fastapi import FastAPI
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.routes.analyze import router

app = FastAPI(
    title="Trade Opportunities API",
    description="Sector market analysis API for India",
    version="1.0"
)

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

app.include_router(router)