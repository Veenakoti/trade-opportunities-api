from fastapi import APIRouter, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.utils.session_store import track_session
from app.services.market_data import fetch_market_data
from app.services.ai_analysis import analyze_sector

router = APIRouter()

limiter = Limiter(key_func=get_remote_address)

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze(request: Request, sector: str):

    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector name")

    session_count = track_session("guest-user")

    market_data = fetch_market_data(sector)

    report = analyze_sector(sector, market_data)

    return {
        "session_requests": session_count,
        "report": report
    }