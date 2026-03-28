from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class BacktestRequest(BaseModel):
    ticker: str = Field(..., description="Ticker symbol, e.g. BBCA.JK, AAPL, BTC-USD")
    start_date: date
    end_date: date
    fast_period: int = Field(10, ge=2, le=250)
    slow_period: int = Field(30, ge=2, le=500)
    initial_capital: float = Field(100_000_000, gt=0)
    commission: float = Field(0.001, ge=0, le=0.05, description="Per-trade commission as decimal, e.g. 0.001 = 0.1%")


class BacktestSummary(BaseModel):
    ticker: str
    start_date: date
    end_date: date
    data_points: int
    latest_price: float
    strategy_return_pct: float
    buyhold_return_pct: float
    buy_signals: int
    sell_signals: int
    final_equity: float
    benchmark_equity: float


class BacktestResponse(BaseModel):
    summary: BacktestSummary
