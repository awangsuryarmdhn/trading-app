from fastapi import APIRouter, HTTPException

from app.schemas.backtest import BacktestRequest, BacktestResponse
from app.services.backtest_service import run_ma_crossover_backtest

router = APIRouter(prefix="/backtest", tags=["backtest"])


@router.post("/ma-crossover", response_model=BacktestResponse)
async def ma_crossover_backtest(payload: BacktestRequest) -> BacktestResponse:
    try:
        return run_ma_crossover_backtest(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    except Exception as e:  # pragma: no cover - generic safety
        raise HTTPException(status_code=500, detail="Internal backtest error") from e
