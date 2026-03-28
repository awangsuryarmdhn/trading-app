from __future__ import annotations

from datetime import datetime

import numpy as np
import pandas as pd
import yfinance as yf

from app.schemas.backtest import BacktestRequest, BacktestResponse, BacktestSummary


def run_ma_crossover_backtest(req: BacktestRequest) -> BacktestResponse:
    """Run simple MA crossover backtest using yfinance data.

    This mirrors the core logic from the Streamlit app but without plotting.
    """
    df = yf.download(
        req.ticker,
        start=req.start_date,
        end=req.end_date,
        progress=False,
    )

    if df.empty:
        raise ValueError("No data available for selected ticker and date range")

    close = df["Close"]
    if hasattr(close, "ndim") and close.ndim > 1:
        close = close.iloc[:, 0]

    df = df.copy()
    df["Price_Close"] = close

    fast = int(req.fast_period)
    slow = int(req.slow_period)
    if fast >= slow:
        raise ValueError("fast_period must be smaller than slow_period")

    df["SMA_Fast"] = close.rolling(window=fast).mean()
    df["SMA_Slow"] = close.rolling(window=slow).mean()

    df["Signal"] = 0
    df.loc[df["SMA_Fast"] > df["SMA_Slow"], "Signal"] = 1
    df.loc[df["SMA_Fast"] < df["SMA_Slow"], "Signal"] = -1

    df["Position"] = df["Signal"].shift(1).fillna(0)

    price_return = close.pct_change().fillna(0)
    trade_flag = df["Position"].diff().abs().fillna(0)

    gross_return = df["Position"] * price_return
    cost = trade_flag * req.commission

    df["Strategy_Return"] = gross_return - cost
    df["Buy_Hold_Return"] = price_return

    df["Strategy_Cum"] = (1 + df["Strategy_Return"]).cumprod()
    df["BuyHold_Cum"] = (1 + df["Buy_Hold_Return"]).cumprod()

    strategy_return = float((df["Strategy_Cum"].iloc[-1] - 1) * 100)
    buyhold_return = float((df["BuyHold_Cum"].iloc[-1] - 1) * 100)

    buy_signals = int((df["Signal"].diff() == 2).sum())
    sell_signals = int((df["Signal"].diff() == -2).sum())

    latest_price_value = float(close.iloc[-1])

    strategy_equity_final = float(req.initial_capital * df["Strategy_Cum"].iloc[-1])
    buyhold_equity_final = float(req.initial_capital * df["BuyHold_Cum"].iloc[-1])

    summary = BacktestSummary(
        ticker=req.ticker.upper(),
        start_date=req.start_date,
        end_date=req.end_date,
        data_points=int(len(df)),
        latest_price=latest_price_value,
        strategy_return_pct=strategy_return,
        buyhold_return_pct=buyhold_return,
        buy_signals=buy_signals,
        sell_signals=sell_signals,
        final_equity=strategy_equity_final,
        benchmark_equity=buyhold_equity_final,
    )

    return BacktestResponse(summary=summary)
