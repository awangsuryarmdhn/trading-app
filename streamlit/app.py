#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
═══════════════════════════════════════════════════════════════════════════════
📊 BACKTESTING TRADING STRATEGY - PROFESSIONAL EDITION
═══════════════════════════════════════════════════════════════════════════════

Aplikasi backtesting strategi trading profesional dengan MongoDB Cloud Database

FITUR UTAMA:
  ✅ Database Cloud MongoDB Atlas (279+ tickers)
  ✅ Real-time search & autocomplete
  ✅ Multiple trading strategies
  ✅ Interactive charts dengan Plotly
  ✅ Performance analytics
  ✅ Export hasil ke CSV/Excel

MARKETS:
  🇮🇩 Indonesia Stock Exchange (IDX)
  🇺🇸 US Stock Market (NYSE, NASDAQ)
  ₿  Cryptocurrency

AUTHOR: 0x0 Trading Team
VERSION: 2.0.0
LAST UPDATE: 2026-03-28
═══════════════════════════════════════════════════════════════════════════════
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

# ═══════════════════════════════════════════════════════════════════════════
# CONFIGURATION & SETUP
# ═══════════════════════════════════════════════════════════════════════════

# Add tools directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / "tools"))
from mongodb_helper import TickerDatabase

# Page configuration
st.set_page_config(
    page_title="Backtesting Trading Strategy Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/backtest',
        'Report a bug': "https://github.com/yourusername/backtest/issues",
        'About': "# Backtesting Trading Strategy v2.0\nProfessional backtesting platform"
    }
)

# ═══════════════════════════════════════════════════════════════════════════
# CUSTOM CSS STYLING
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("""
<style>
    /* Main header styling */
    .main-header {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(120deg, #1f77b4, #2ca02c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
        padding: 1rem 0;
    }
    
    /* Subtitle styling */
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* Metric card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        color: white;
        margin: 0.5rem 0;
    }
    
    .metric-card-success {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
    }
    
    .metric-card-warning {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    .metric-card-info {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    
    /* Info box styling */
    .info-box {
        background-color: #f0f8ff;
        border-left: 5px solid #1f77b4;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .success-box {
        background-color: #f0fff4;
        border-left: 5px solid #28a745;
    }
    
    .warning-box {
        background-color: #fffbf0;
        border-left: 5px solid #ffc107;
    }
    
    /* Ticker preview card */
    .ticker-preview {
        background: #f8f9fa;
        border: 2px solid #e9ecef;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        color: #999;
        padding: 2rem 0;
        margin-top: 3rem;
        border-top: 1px solid #eee;
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# DATABASE CONNECTION & CACHING
# ═══════════════════════════════════════════════════════════════════════════

@st.cache_resource
def get_database():
    """
    Initialize and cache MongoDB database connection
    
    Returns:
        TickerDatabase: Connected database instance
        
    Raises:
        Exception: If connection fails
    """
    db = TickerDatabase()
    try:
        db.connect()
        return db
    except Exception as e:
        st.error(f"❌ **MongoDB Connection Failed**")
        st.error(f"Error: {str(e)}")
        st.info("""
        💡 **Troubleshooting:**
        1. Check `.env` file exists with `MONGODB_URI`
        2. Verify MongoDB Atlas network access (allow 0.0.0.0/0)
        3. Check database credentials
        4. See `docs/MONGODB_CONNECTION_ISSUE.md` for Python 3.14 SSL issues
        """)
        st.stop()

@st.cache_data(ttl=600)
def load_tickers_from_mongodb(market=None):
    """
    Load tickers from MongoDB with 10-minute cache
    
    Args:
        market (str, optional): Filter by market (US, Indonesia, Crypto)
        
    Returns:
        list: List of ticker dictionaries
    """
    db = get_database()
    return db.get_all_tickers(market=market)

@st.cache_data(ttl=300)
def search_tickers_cached(query, market=None):
    """
    Search tickers with 5-minute cache
    
    Args:
        query (str): Search query (symbol or name)
        market (str, optional): Filter by market
        
    Returns:
        list: Matching tickers (max 100)
    """
    db = get_database()
    return db.search_tickers(query, market=market, limit=100)

# ═══════════════════════════════════════════════════════════════════════════
# TRADING STRATEGY FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════

def calculate_moving_average_strategy(df, fast_period, slow_period, commission):
    """
    Calculate Moving Average Crossover Strategy
    
    Strategy Logic:
        - BUY when Fast MA crosses above Slow MA
        - SELL when Fast MA crosses below Slow MA
    
    Args:
        df (DataFrame): Price data with 'Close' column
        fast_period (int): Fast moving average period
        slow_period (int): Slow moving average period
        commission (float): Trading commission (e.g., 0.001 for 0.1%)
        
    Returns:
        DataFrame: Original data with strategy columns added
    """
    # Extract close price
    close_data = df['Close']
    close_series = close_data.iloc[:, 0] if hasattr(close_data, "ndim") and close_data.ndim > 1 else close_data
    df['Price_Close'] = close_series
    
    # Calculate moving averages
    df['SMA_Fast'] = close_series.rolling(window=fast_period).mean()
    df['SMA_Slow'] = close_series.rolling(window=slow_period).mean()
    
    # Generate signals
    df['Signal'] = 0
    df.loc[df['SMA_Fast'] > df['SMA_Slow'], 'Signal'] = 1   # Long position
    df.loc[df['SMA_Fast'] < df['SMA_Slow'], 'Signal'] = -1  # Short/No position
    
    # Calculate positions (shift to avoid look-ahead bias)
    df['Position'] = df['Signal'].shift(1).fillna(0)
    
    # Calculate returns
    price_return = close_series.pct_change().fillna(0)
    trade_flag = df['Position'].diff().abs().fillna(0)
    
    # Strategy returns (with commission)
    gross_return = df['Position'] * price_return
    cost = trade_flag * commission
    df['Strategy_Return'] = gross_return - cost
    
    # Buy & Hold returns
    df['Buy_Hold_Return'] = price_return
    
    # Cumulative returns
    df['Strategy_Cum'] = (1 + df['Strategy_Return']).cumprod()
    df['BuyHold_Cum'] = (1 + df['Buy_Hold_Return']).cumprod()
    
    return df

def calculate_rsi_strategy(df, rsi_period, oversold, overbought, commission):
    """
    Calculate RSI (Relative Strength Index) Strategy
    
    Strategy Logic:
        - BUY when RSI < oversold level (e.g., 30)
        - SELL when RSI > overbought level (e.g., 70)
    
    Args:
        df (DataFrame): Price data
        rsi_period (int): RSI calculation period
        oversold (int): Oversold threshold
        overbought (int): Overbought threshold
        commission (float): Trading commission
        
    Returns:
        DataFrame: Data with RSI strategy columns
    """
    close_data = df['Close']
    close_series = close_data.iloc[:, 0] if hasattr(close_data, "ndim") and close_data.ndim > 1 else close_data
    df['Price_Close'] = close_series
    
    # Calculate RSI
    delta = close_series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=rsi_period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=rsi_period).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    
    # Generate signals
    df['Signal'] = 0
    df.loc[df['RSI'] < oversold, 'Signal'] = 1   # Buy signal
    df.loc[df['RSI'] > overbought, 'Signal'] = -1  # Sell signal
    
    # Calculate positions and returns
    df['Position'] = df['Signal'].shift(1).fillna(0)
    price_return = close_series.pct_change().fillna(0)
    trade_flag = df['Position'].diff().abs().fillna(0)
    
    gross_return = df['Position'] * price_return
    cost = trade_flag * commission
    df['Strategy_Return'] = gross_return - cost
    df['Buy_Hold_Return'] = price_return
    
    df['Strategy_Cum'] = (1 + df['Strategy_Return']).cumprod()
    df['BuyHold_Cum'] = (1 + df['Buy_Hold_Return']).cumprod()
    
    return df

# ═══════════════════════════════════════════════════════════════════════════
# HEADER & TITLE
# ═══════════════════════════════════════════════════════════════════════════

st.markdown('<div class="main-header">📊 Backtesting Trading Strategy Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Professional Backtesting Platform · MongoDB Cloud · Real-time Analytics</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# SIDEBAR - CONFIGURATION PANEL
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.header("⚙️ Configuration Panel")

# Database connection status
st.sidebar.markdown("### 📡 Database Status")
try:
    db = get_database()
    total_count = db.count_tickers()
    st.sidebar.success(f"✅ **Connected to MongoDB**")
    st.sidebar.info(f"📊 **{total_count} tickers** available")
except Exception as e:
    st.sidebar.error("❌ **Database Offline**")
    st.stop()

st.sidebar.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════
# MARKET SELECTION
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.markdown("### 🌍 Market Selection")
market = st.sidebar.selectbox(
    "Choose market:",
    ["🇮🇩 Indonesia (IDX)", "🇺🇸 US Stocks", "₿ Cryptocurrency", "🔍 All Markets"],
    index=0,
    help="Select the market to filter tickers"
)

# Map market selection to database value
market_map = {
    "🇮🇩 Indonesia (IDX)": "Indonesia",
    "🇺🇸 US Stocks": "US",
    "₿ Cryptocurrency": "Crypto",
    "🔍 All Markets": None
}
selected_market = market_map[market]

# ═══════════════════════════════════════════════════════════════════════════
# TICKER SEARCH & SELECTION
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.markdown("### 🔍 Ticker Search")
search_input = st.sidebar.text_input(
    "Search ticker or company:",
    placeholder="e.g., AAPL, BBCA, BTC-USD...",
    help="Type to search from MongoDB cloud database"
)

# Perform search
with st.spinner("🔍 Searching database..."):
    if search_input:
        search_results = search_tickers_cached(search_input, selected_market)
    else:
        search_results = load_tickers_from_mongodb(selected_market)

# Limit results
if len(search_results) > 100:
    st.sidebar.warning(f"⚠️ {len(search_results)} results found. Showing first 100.")
    search_results = search_results[:100]

# Create dropdown options
if search_results:
    ticker_options = {
        f"{t['symbol']} - {t['name']} ({t['exchange']})": t['symbol']
        for t in search_results
    }
    
    selected_option = st.sidebar.selectbox(
        f"📊 Select ticker ({len(search_results)} results):",
        list(ticker_options.keys()),
        index=0
    )
    ticker = ticker_options[selected_option]
    ticker_info = next((t for t in search_results if t['symbol'] == ticker), None)
else:
    st.sidebar.warning("⚠️ No tickers found")
    ticker = "AAPL"
    ticker_info = None

# ═══════════════════════════════════════════════════════════════════════════
# TICKER PREVIEW
# ═══════════════════════════════════════════════════════════════════════════

if ticker_info:
    with st.sidebar.expander("👁️ Ticker Preview", expanded=True):
        st.markdown(f"""
        <div class="ticker-preview">
            <h4>{ticker_info['symbol']}</h4>
            <p><strong>Name:</strong> {ticker_info['name']}</p>
            <p><strong>Exchange:</strong> {ticker_info['exchange']}</p>
            <p><strong>Sector:</strong> {ticker_info['sector']}</p>
            <p><strong>Market:</strong> {ticker_info['market']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Try to fetch current price
        with st.spinner("Loading price..."):
            try:
                ticker_obj = yf.Ticker(ticker)
                info = ticker_obj.info
                current_price = info.get('currentPrice') or info.get('regularMarketPrice') or info.get('previousClose')
                
                if current_price:
                    st.metric("💵 Current Price", f"${current_price:,.2f}")
                else:
                    st.info("Price data unavailable")
            except:
                st.info("Price preview unavailable")

st.sidebar.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════
# DATE RANGE SELECTION
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.markdown("### 📅 Date Range")
col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input(
        "Start Date",
        datetime.now() - timedelta(days=365*2),
        help="Backtest start date"
    )
with col2:
    end_date = st.date_input(
        "End Date",
        datetime.now(),
        help="Backtest end date"
    )

# Validate date range
if start_date >= end_date:
    st.sidebar.error("❌ Start date must be before end date!")

st.sidebar.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════
# STRATEGY SELECTION & PARAMETERS
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.markdown("### 🎯 Trading Strategy")
strategy_type = st.sidebar.selectbox(
    "Select strategy:",
    ["Moving Average Crossover", "RSI Strategy"],
    help="Choose your trading strategy"
)

# Strategy-specific parameters
if strategy_type == "Moving Average Crossover":
    st.sidebar.markdown("**MA Parameters:**")
    fast_period = st.sidebar.slider(
        "Fast MA Period:",
        min_value=5,
        max_value=50,
        value=10,
        step=1,
        help="Short-term moving average period"
    )
    slow_period = st.sidebar.slider(
        "Slow MA Period:",
        min_value=20,
        max_value=200,
        value=50,
        step=5,
        help="Long-term moving average period"
    )
    
    if fast_period >= slow_period:
        st.sidebar.error("❌ Fast MA must be < Slow MA!")

elif strategy_type == "RSI Strategy":
    st.sidebar.markdown("**RSI Parameters:**")
    rsi_period = st.sidebar.slider(
        "RSI Period:",
        min_value=7,
        max_value=30,
        value=14,
        step=1,
        help="RSI calculation period"
    )
    oversold = st.sidebar.slider(
        "Oversold Level:",
        min_value=20,
        max_value=40,
        value=30,
        step=5,
        help="Buy when RSI below this level"
    )
    overbought = st.sidebar.slider(
        "Overbought Level:",
        min_value=60,
        max_value=80,
        value=70,
        step=5,
        help="Sell when RSI above this level"
    )

st.sidebar.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════
# TRADING SETTINGS
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.markdown("### 💰 Trading Settings")
initial_capital = st.sidebar.number_input(
    "Initial Capital (IDR):",
    min_value=1_000_000,
    max_value=10_000_000_000,
    value=100_000_000,
    step=10_000_000,
    format="%d",
    help="Starting capital for backtest"
)

commission = st.sidebar.slider(
    "Commission (%):",
    min_value=0.0,
    max_value=1.0,
    value=0.1,
    step=0.05,
    help="Trading commission per transaction"
) / 100

st.sidebar.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════
# DISPLAY OPTIONS
# ═══════════════════════════════════════════════════════════════════════════

st.sidebar.markdown("### 📌 Display Options")
show_signals = st.sidebar.checkbox("Show trade signals on chart", True)
show_indicators = st.sidebar.checkbox("Show technical indicators", True)
show_statistics = st.sidebar.checkbox("Show detailed statistics", True)

st.sidebar.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════
# RUN BACKTEST BUTTON
# ═══════════════════════════════════════════════════════════════════════════

run_backtest = st.sidebar.button(
    "🚀 RUN BACKTEST",
    type="primary",
    use_container_width=True,
    help="Click to start backtesting"
)

# ═══════════════════════════════════════════════════════════════════════════
# MAIN CONTENT AREA
# ═══════════════════════════════════════════════════════════════════════════

if run_backtest:
    # Validate inputs
    if start_date >= end_date:
        st.error("❌ Invalid date range!")
        st.stop()
    
    # Download data
    st.markdown("## 📥 Downloading Market Data")
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        status_text.text(f"📡 Fetching data for {ticker}...")
        progress_bar.progress(25)
        
        df = yf.download(ticker, start=start_date, end=end_date, progress=False)
        progress_bar.progress(50)
        
        if df.empty:
            st.error("❌ No data available for the selected period!")
            st.stop()
        
        status_text.text(f"✅ Downloaded {len(df)} days of data")
        progress_bar.progress(100)
        
        # Data summary
        st.markdown("### 📊 Data Summary")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📈 Data Points", f"{len(df):,}")
        with col2:
            st.metric("📅 Start Date", df.index[0].strftime('%Y-%m-%d'))
        with col3:
            st.metric("📅 End Date", df.index[-1].strftime('%Y-%m-%d'))
        with col4:
            close_data = df['Close']
            close_series = close_data.iloc[:, 0] if hasattr(close_data, "ndim") and close_data.ndim > 1 else close_data
            latest_price = float(close_series.iloc[-1])
            st.metric("💵 Latest Price", f"${latest_price:,.2f}")
        
        st.markdown("---")
        
        # ═══════════════════════════════════════════════════════════════════
        # STRATEGY CALCULATION
        # ═══════════════════════════════════════════════════════════════════
        
        st.markdown("## 🎯 Strategy Performance")
        
        if strategy_type == "Moving Average Crossover":
            df = calculate_moving_average_strategy(df, fast_period, slow_period, commission)
            strategy_name = f"MA({fast_period}/{slow_period})"
            
        elif strategy_type == "RSI Strategy":
            df = calculate_rsi_strategy(df, rsi_period, oversold, overbought, commission)
            strategy_name = f"RSI({rsi_period})"
        
        # Calculate performance metrics
        strategy_return = (df['Strategy_Cum'].iloc[-1] - 1) * 100
        buyhold_return = (df['BuyHold_Cum'].iloc[-1] - 1) * 100
        outperformance = strategy_return - buyhold_return
        
        # Count trades
        buy_signals = (df['Signal'].diff() == 2).sum() if strategy_type == "Moving Average Crossover" else (df['Signal'].diff() > 0).sum()
        sell_signals = (df['Signal'].diff() == -2).sum() if strategy_type == "Moving Average Crossover" else (df['Signal'].diff() < 0).sum()
        total_trades = buy_signals + sell_signals
        
        # Display performance metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card metric-card-success">
                <h3>🎯 Strategy Return</h3>
                <h2>{strategy_return:.2f}%</h2>
                <p>vs Buy & Hold: {outperformance:+.2f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card metric-card-info">
                <h3>📊 Buy & Hold</h3>
                <h2>{buyhold_return:.2f}%</h2>
                <p>Passive strategy</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card metric-card-warning">
                <h3>🔄 Total Trades</h3>
                <h2>{total_trades}</h2>
                <p>Buy: {buy_signals} | Sell: {sell_signals}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            final_capital = initial_capital * df['Strategy_Cum'].iloc[-1]
            profit = final_capital - initial_capital
            st.markdown(f"""
            <div class="metric-card">
                <h3>💰 Final Capital</h3>
                <h2>Rp {final_capital:,.0f}</h2>
                <p>Profit: Rp {profit:,.0f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # ═══════════════════════════════════════════════════════════════════
        # DETAILED STATISTICS
        # ═══════════════════════════════════════════════════════════════════
        
        if show_statistics:
            st.markdown("### 📈 Detailed Statistics")
            
            # Calculate additional metrics
            strategy_returns = df['Strategy_Return']
            winning_trades = strategy_returns[strategy_returns > 0]
            losing_trades = strategy_returns[strategy_returns < 0]
            
            win_rate = (len(winning_trades) / len(strategy_returns[strategy_returns != 0]) * 100) if len(strategy_returns[strategy_returns != 0]) > 0 else 0
            avg_win = winning_trades.mean() * 100 if len(winning_trades) > 0 else 0
            avg_loss = losing_trades.mean() * 100 if len(losing_trades) > 0 else 0
            
            # Sharpe Ratio (annualized)
            sharpe_ratio = (strategy_returns.mean() / strategy_returns.std() * np.sqrt(252)) if strategy_returns.std() != 0 else 0
            
            # Maximum Drawdown
            cumulative = df['Strategy_Cum']
            running_max = cumulative.cummax()
            drawdown = (cumulative - running_max) / running_max
            max_drawdown = drawdown.min() * 100
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("🎯 Win Rate", f"{win_rate:.1f}%")
            with col2:
                st.metric("📈 Avg Win", f"{avg_win:.2f}%")
            with col3:
                st.metric("📉 Avg Loss", f"{avg_loss:.2f}%")
            with col4:
                st.metric("📊 Sharpe Ratio", f"{sharpe_ratio:.2f}")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("📉 Max Drawdown", f"{max_drawdown:.2f}%")
            with col2:
                st.metric("🔢 Winning Trades", len(winning_trades))
            with col3:
                st.metric("🔢 Losing Trades", len(losing_trades))
            with col4:
                profit_factor = abs(winning_trades.sum() / losing_trades.sum()) if len(losing_trades) > 0 and losing_trades.sum() != 0 else 0
                st.metric("💹 Profit Factor", f"{profit_factor:.2f}")
            
            st.markdown("---")
        
        # ═══════════════════════════════════════════════════════════════════
        # INTERACTIVE CHARTS
        # ═══════════════════════════════════════════════════════════════════
        
        st.markdown("### 📊 Interactive Charts")
        
        # Create subplots
        if strategy_type == "Moving Average Crossover":
            fig = make_subplots(
                rows=2, cols=1,
                shared_xaxes=True,
                vertical_spacing=0.08,
                subplot_titles=(
                    f'Price & Moving Averages - {ticker}',
                    'Cumulative Returns Comparison'
                ),
                row_heights=[0.6, 0.4]
            )
            
            # Price chart
            close_plot = df['Price_Close']
            fig.add_trace(
                go.Scatter(
                    x=df.index,
                    y=close_plot,
                    name='Close Price',
                    line=dict(color='#1f77b4', width=2),
                    hovertemplate='<b>Date</b>: %{x}<br><b>Price</b>: $%{y:.2f}<extra></extra>'
                ),
                row=1, col=1
            )
            
            # Moving averages
            if show_indicators:
                fig.add_trace(
                    go.Scatter(
                        x=df.index,
                        y=df['SMA_Fast'],
                        name=f'SMA {fast_period}',
                        line=dict(color='#2ca02c', width=1.5),
                        hovertemplate='<b>Fast MA</b>: $%{y:.2f}<extra></extra>'
                    ),
                    row=1, col=1
                )
                fig.add_trace(
                    go.Scatter(
                        x=df.index,
                        y=df['SMA_Slow'],
                        name=f'SMA {slow_period}',
                        line=dict(color='#d62728', width=1.5),
                        hovertemplate='<b>Slow MA</b>: $%{y:.2f}<extra></extra>'
                    ),
                    row=1, col=1
                )
            
            # Trade signals
            if show_signals:
                trade_flag = df['Position'].diff().fillna(0)
                buys = (trade_flag > 0)
                sells = (trade_flag < 0)
                
                fig.add_trace(
                    go.Scatter(
                        x=df.index[buys],
                        y=close_plot[buys],
                        mode='markers',
                        name='Buy Signal',
                        marker=dict(
                            color='#2ca02c',
                            size=12,
                            symbol='triangle-up',
                            line=dict(color='white', width=1)
                        ),
                        hovertemplate='<b>BUY</b><br>Price: $%{y:.2f}<extra></extra>'
                    ),
                    row=1, col=1
                )
                fig.add_trace(
                    go.Scatter(
                        x=df.index[sells],
                        y=close_plot[sells],
                        mode='markers',
                        name='Sell Signal',
                        marker=dict(
                            color='#d62728',
                            size=12,
                            symbol='triangle-down',
                            line=dict(color='white', width=1)
                        ),
                        hovertemplate='<b>SELL</b><br>Price: $%{y:.2f}<extra></extra>'
                    ),
                    row=1, col=1
                )
        
        elif strategy_type == "RSI Strategy":
            fig = make_subplots(
                rows=3, cols=1,
                shared_xaxes=True,
                vertical_spacing=0.06,
                subplot_titles=(
                    f'Price Chart - {ticker}',
                    'RSI Indicator',
                    'Cumulative Returns'
                ),
                row_heights=[0.5, 0.25, 0.25]
            )
            
            # Price chart
            close_plot = df['Price_Close']
            fig.add_trace(
                go.Scatter(
                    x=df.index,
                    y=close_plot,
                    name='Close Price',
                    line=dict(color='#1f77b4', width=2)
                ),
                row=1, col=1
            )
            
            # Trade signals
            if show_signals:
                trade_flag = df['Position'].diff().fillna(0)
                buys = (trade_flag > 0)
                sells = (trade_flag < 0)
                
                fig.add_trace(
                    go.Scatter(
                        x=df.index[buys],
                        y=close_plot[buys],
                        mode='markers',
                        name='Buy Signal',
                        marker=dict(color='#2ca02c', size=12, symbol='triangle-up')
                    ),
                    row=1, col=1
                )
                fig.add_trace(
                    go.Scatter(
                        x=df.index[sells],
                        y=close_plot[sells],
                        mode='markers',
                        name='Sell Signal',
                        marker=dict(color='#d62728', size=12, symbol='triangle-down')
                    ),
                    row=1, col=1
                )
            
            # RSI indicator
            if show_indicators:
                fig.add_trace(
                    go.Scatter(
                        x=df.index,
                        y=df['RSI'],
                        name='RSI',
                        line=dict(color='#9467bd', width=2)
                    ),
                    row=2, col=1
                )
                
                # Overbought/Oversold lines
                fig.add_hline(y=overbought, line_dash="dash", line_color="red", row=2, col=1)
                fig.add_hline(y=oversold, line_dash="dash", line_color="green", row=2, col=1)
                fig.add_hline(y=50, line_dash="dot", line_color="gray", row=2, col=1)
        
        # Cumulative returns (common for both strategies)
        returns_row = 2 if strategy_type == "Moving Average Crossover" else 3
        
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['Strategy_Cum'],
                name=f'{strategy_name} Strategy',
                line=dict(color='#2ca02c', width=2.5),
                fill='tonexty',
                hovertemplate='<b>Strategy</b>: %{y:.2f}x<extra></extra>'
            ),
            row=returns_row, col=1
        )
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['BuyHold_Cum'],
                name='Buy & Hold',
                line=dict(color='#ff7f0e', width=2.5),
                hovertemplate='<b>Buy & Hold</b>: %{y:.2f}x<extra></extra>'
            ),
            row=returns_row, col=1
        )
        
        # Update layout
        fig.update_layout(
            height=900,
            showlegend=True,
            hovermode='x unified',
            template='plotly_white',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        fig.update_xaxes(title_text="Date", row=returns_row, col=1)
        fig.update_yaxes(title_text="Price ($)", row=1, col=1)
        if strategy_type == "RSI Strategy":
            fig.update_yaxes(title_text="RSI", row=2, col=1)
        fig.update_yaxes(title_text="Cumulative Return", row=returns_row, col=1)
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # ═══════════════════════════════════════════════════════════════════
        # DATA EXPORT
        # ═══════════════════════════════════════════════════════════════════
        
        st.markdown("### 💾 Export Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # CSV Export
            csv = df.to_csv()
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"backtest_{ticker}_{strategy_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Summary Report
            summary_report = f"""
BACKTEST SUMMARY REPORT
{'='*60}

Ticker: {ticker}
Strategy: {strategy_type}
Period: {start_date} to {end_date}
Initial Capital: Rp {initial_capital:,.0f}
Commission: {commission*100:.2f}%

PERFORMANCE METRICS
{'='*60}
Strategy Return: {strategy_return:.2f}%
Buy & Hold Return: {buyhold_return:.2f}%
Outperformance: {outperformance:+.2f}%

Final Capital: Rp {final_capital:,.0f}
Total Profit/Loss: Rp {profit:,.0f}

TRADING STATISTICS
{'='*60}
Total Trades: {total_trades}
Buy Signals: {buy_signals}
Sell Signals: {sell_signals}
Win Rate: {win_rate:.1f}%
Average Win: {avg_win:.2f}%
Average Loss: {avg_loss:.2f}%

RISK METRICS
{'='*60}
Sharpe Ratio: {sharpe_ratio:.2f}
Maximum Drawdown: {max_drawdown:.2f}%
Profit Factor: {profit_factor:.2f}

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
            st.download_button(
                label="📄 Download Report",
                data=summary_report,
                file_name=f"report_{ticker}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                use_container_width=True
            )
        
    except Exception as e:
        st.error(f"❌ **Error occurred during backtesting:**")
        st.error(f"```\n{str(e)}\n```")
        st.exception(e)

else:
    # ═══════════════════════════════════════════════════════════════════════
    # WELCOME SCREEN
    # ═══════════════════════════════════════════════════════════════════════
    
    st.markdown("""
    <div class="info-box">
        <h2>👋 Welcome to Backtesting Trading Strategy Pro!</h2>
        <p>Professional platform untuk backtesting strategi trading dengan data real-time dari MongoDB Cloud.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### ✨ Key Features
        
        - **☁️ Cloud Database**: MongoDB Atlas dengan 279+ tickers
        - **🔍 Smart Search**: Real-time search & autocomplete
        - **📊 Multiple Strategies**: MA Crossover, RSI, dan lainnya
        - **📈 Interactive Charts**: Visualisasi dengan Plotly
        - **📉 Risk Analytics**: Sharpe ratio, drawdown, win rate
        - **💾 Export Data**: CSV & detailed reports
        """)
    
    with col2:
        st.markdown("""
        ### 🚀 Quick Start Guide
        
        1. **🌍 Select Market**: Pilih Indonesia, US, atau Crypto
        2. **🔍 Search Ticker**: Cari saham/crypto yang ingin ditest
        3. **📅 Set Date Range**: Tentukan periode backtesting
        4. **🎯 Choose Strategy**: Pilih strategi trading
        5. **⚙️ Configure Parameters**: Atur parameter strategi
        6. **🚀 Run Backtest**: Klik tombol untuk mulai!
        """)
    
    st.markdown("---")
    
    st.markdown("### 📊 Database Statistics")
    
    try:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            us_count = db.count_tickers("US")
            st.markdown(f"""
            <div class="metric-card metric-card-info">
                <h3>🇺🇸 US Stocks</h3>
                <h2>{us_count}</h2>
                <p>NYSE & NASDAQ</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            idx_count = db.count_tickers("Indonesia")
            st.markdown(f"""
            <div class="metric-card metric-card-success">
                <h3>🇮🇩 Indonesia</h3>
                <h2>{idx_count}</h2>
                <p>IDX Stocks</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            crypto_count = db.count_tickers("Crypto")
            st.markdown(f"""
            <div class="metric-card metric-card-warning">
                <h3>₿ Crypto</h3>
                <h2>{crypto_count}</h2>
                <p>Cryptocurrencies</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            total = db.count_tickers()
            st.markdown(f"""
            <div class="metric-card">
                <h3>📊 Total</h3>
                <h2>{total}</h2>
                <p>All Markets</p>
            </div>
            """, unsafe_allow_html=True)
    
    except Exception as e:
        st.error(f"❌ Database error: {str(e)}")
    
    st.markdown("---")
    
    st.markdown("""
    <div class="success-box">
        <h3>💡 Tips for Better Backtesting</h3>
        <ul>
            <li>📅 Use at least 1-2 years of data for reliable results</li>
            <li>🎯 Test multiple strategies and compare performance</li>
            <li>📊 Consider commission costs in your analysis</li>
            <li>📉 Check maximum drawdown for risk assessment</li>
            <li>🔄 Backtest results don't guarantee future performance</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("""
<div class="footer">
    <p>📊 <strong>Backtesting Trading Strategy Pro v2.0</strong></p>
    <p>☁️ Powered by MongoDB Atlas | 📈 Built with Streamlit & Plotly</p>
    <p>Made with ❤️ by 0x0 Trading Team | © 2026</p>
</div>
""", unsafe_allow_html=True)
