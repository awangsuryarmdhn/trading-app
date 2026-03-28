#!/usr/bin/env python3
"""
🚀 BACKTESTING WEB APP - MongoDB Cloud Version
Interactive backtesting with MongoDB Atlas cloud database

Features:
  ✅ Real-time search from MongoDB cloud
  ✅ 279+ tickers (US, Indonesia, Crypto)
  ✅ Fast autocomplete with caching
  ✅ Live ticker preview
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

# Add tools directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "tools"))
from mongodb_helper import TickerDatabase

# Page config
st.set_page_config(
    page_title="Backtest Trading Strategy - Cloud",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-metric {
        border-left-color: #28a745;
    }
</style>
""", unsafe_allow_html=True)

# Initialize MongoDB connection
@st.cache_resource
def get_database():
    """Get cached MongoDB connection"""
    db = TickerDatabase()
    try:
        db.connect()
        return db
    except Exception as e:
        st.error(f"❌ MongoDB connection failed: {str(e)}")
        st.info("💡 Make sure you have configured .env file with MONGODB_URI")
        st.stop()

# Load ticker data from MongoDB
@st.cache_data(ttl=600)  # Cache for 10 minutes
def load_tickers_from_mongodb(market=None):
    """Load tickers from MongoDB with caching"""
    db = get_database()
    return db.get_all_tickers(market=market)

# Search tickers
@st.cache_data(ttl=300)
def search_tickers_cached(query, market=None):
    """Search tickers with caching"""
    db = get_database()
    return db.search_tickers(query, market=market, limit=100)

# Title
st.markdown('<div class="main-header">☁️ Backtest Trading Strategy - Cloud Edition</div>', unsafe_allow_html=True)
st.markdown("**MongoDB Cloud Database · Real-time Search · 279+ Tickers**")

# Sidebar - Configuration
st.sidebar.header("⚙️ Configuration")

# Database status
try:
    db = get_database()
    total_count = db.count_tickers()
    st.sidebar.success(f"☁️ Connected to MongoDB")
    st.sidebar.caption(f"📊 {total_count} tickers available")
except Exception as e:
    st.sidebar.error("❌ Database offline")
    st.stop()

# Market Selection
market = st.sidebar.selectbox(
    "🌍 Select Market:",
    ["🇮🇩 Indonesia", "🇺🇸 US Stocks", "₿ Cryptocurrency", "🔍 Search All"],
    index=0
)

# Map market selection to database value
market_map = {
    "🇮🇩 Indonesia": "Indonesia",
    "🇺🇸 US Stocks": "US",
    "₿ Cryptocurrency": "Crypto",
    "🔍 Search All": None
}
selected_market = market_map[market]

# Smart search
st.sidebar.subheader("🔍 Smart Search")
search_input = st.sidebar.text_input(
    "Type ticker or company name:",
    placeholder="e.g., AAPL, Bank BCA, Bitcoin...",
    help="Search from MongoDB cloud database"
)

# Perform search
if search_input:
    search_results = search_tickers_cached(search_input, selected_market)
else:
    search_results = load_tickers_from_mongodb(selected_market)

# Limit display to 100 results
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
        f"📊 Select from {len(search_results)} results:",
        list(ticker_options.keys()),
        index=0
    )
    ticker = ticker_options[selected_option]
    
    # Get ticker info
    ticker_info = next((t for t in search_results if t['symbol'] == ticker), None)
else:
    st.sidebar.warning("⚠️ No tickers found")
    ticker = "AAPL"
    ticker_info = None

# Live Preview
if ticker_info:
    with st.sidebar.expander("👁️ Live Preview", expanded=True):
        st.markdown(f"**Symbol:** `{ticker_info['symbol']}`")
        st.markdown(f"**Name:** {ticker_info['name']}")
        st.markdown(f"**Exchange:** {ticker_info['exchange']}")
        st.markdown(f"**Sector:** {ticker_info['sector']}")
        
        with st.spinner("Loading price..."):
            try:
                ticker_obj = yf.Ticker(ticker)
                info = ticker_obj.info
                current_price = info.get('currentPrice') or info.get('regularMarketPrice') or info.get('previousClose')
                
                if current_price:
                    st.metric("Current Price", f"${current_price:,.2f}")
            except:
                st.info("Price preview unavailable")

# Date range
st.sidebar.subheader("📅 Date Range")
col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input("Start", datetime.now() - timedelta(days=365*3))
with col2:
    end_date = st.date_input("End", datetime.now())

# Strategy parameters
st.sidebar.subheader("🎯 Strategy Parameters")
strategy_type = st.sidebar.selectbox(
    "Strategy:",
    ["Moving Average Crossover", "RSI Strategy", "Bollinger Bands"]
)

if strategy_type == "Moving Average Crossover":
    fast_period = st.sidebar.slider("Fast MA Period:", 5, 50, 10, 1)
    slow_period = st.sidebar.slider("Slow MA Period:", 20, 200, 30, 5)

# Capital and commission
st.sidebar.subheader("💰 Trading Settings")
initial_capital = st.sidebar.number_input(
    "Initial Capital:",
    min_value=1_000_000,
    max_value=10_000_000_000,
    value=100_000_000,
    step=10_000_000,
    format="%d"
)
commission = st.sidebar.slider("Commission (%):", 0.0, 1.0, 0.1, 0.05) / 100

# Display options
st.sidebar.subheader("📌 Display Options")
show_signals = st.sidebar.checkbox("Show trade signals", True)

# Run button
run_backtest = st.sidebar.button("🚀 Run Backtest", type="primary", use_container_width=True)

# Main content
if run_backtest:
    with st.spinner(f"📥 Downloading data for {ticker}..."):
        try:
            df = yf.download(ticker, start=start_date, end=end_date, progress=False)
            
            if df.empty:
                st.error("❌ No data available!")
                st.stop()
            
            st.success(f"✅ Downloaded {len(df)} days of data")
            
            # Display metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("📊 Data Points", len(df))
            with col2:
                st.metric("📅 From", df.index[0].strftime('%Y-%m-%d'))
            with col3:
                st.metric("📅 To", df.index[-1].strftime('%Y-%m-%d'))
            with col4:
                close_data = df['Close']
                close_series = close_data.iloc[:, 0] if hasattr(close_data, "ndim") and close_data.ndim > 1 else close_data
                df['Price_Close'] = close_series
                latest_price = float(close_series.iloc[-1])
                st.metric("💵 Latest Price", f"{latest_price:,.2f}")
            
            # Strategy calculation
            st.subheader("📈 Strategy Performance")
            
            if strategy_type == "Moving Average Crossover":
                close_series = df['Price_Close']
                df['SMA_Fast'] = close_series.rolling(window=fast_period).mean()
                df['SMA_Slow'] = close_series.rolling(window=slow_period).mean()
                
                df['Signal'] = 0
                df.loc[df['SMA_Fast'] > df['SMA_Slow'], 'Signal'] = 1
                df.loc[df['SMA_Fast'] < df['SMA_Slow'], 'Signal'] = -1
                
                df['Position'] = df['Signal'].shift(1).fillna(0)
                price_return = close_series.pct_change().fillna(0)
                trade_flag = df['Position'].diff().abs().fillna(0)
                
                gross_return = df['Position'] * price_return
                cost = trade_flag * commission
                
                df['Strategy_Return'] = gross_return - cost
                df['Buy_Hold_Return'] = price_return
                
                df['Strategy_Cum'] = (1 + df['Strategy_Return']).cumprod()
                df['BuyHold_Cum'] = (1 + df['Buy_Hold_Return']).cumprod()
                
                strategy_return = (df['Strategy_Cum'].iloc[-1] - 1) * 100
                buyhold_return = (df['BuyHold_Cum'].iloc[-1] - 1) * 100
                
                # Display metrics
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.markdown('<div class="metric-card success-metric">', unsafe_allow_html=True)
                    st.metric("Strategy Return", f"{strategy_return:.2f}%", 
                             delta=f"{strategy_return - buyhold_return:.2f}% vs B&H")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col2:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.metric("Buy & Hold Return", f"{buyhold_return:.2f}%")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col3:
                    buy_signals = (df['Signal'].diff() == 2).sum()
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.metric("Buy Signals", buy_signals)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col4:
                    sell_signals = (df['Signal'].diff() == -2).sum()
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.metric("Sell Signals", sell_signals)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Chart
                st.subheader("📊 Interactive Chart")
                fig = make_subplots(
                    rows=2, cols=1,
                    shared_xaxes=True,
                    vertical_spacing=0.1,
                    subplot_titles=('Price & Moving Averages', 'Cumulative Returns'),
                    row_heights=[0.6, 0.4]
                )
                
                close_plot = df['Price_Close']
                fig.add_trace(
                    go.Scatter(x=df.index, y=close_plot, name='Close Price', 
                              line=dict(color='blue', width=2)),
                    row=1, col=1
                )
                
                if show_signals:
                    trade_flag = df['Position'].diff().fillna(0)
                    buys = (trade_flag > 0)
                    sells = (trade_flag < 0)
                    
                    fig.add_trace(
                        go.Scatter(x=df.index[buys], y=close_plot[buys],
                                  mode='markers', name='Buy',
                                  marker=dict(color='green', size=10, symbol='triangle-up')),
                        row=1, col=1
                    )
                    fig.add_trace(
                        go.Scatter(x=df.index[sells], y=close_plot[sells],
                                  mode='markers', name='Sell',
                                  marker=dict(color='red', size=10, symbol='triangle-down')),
                        row=1, col=1
                    )
                
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['SMA_Fast'], name=f'SMA {fast_period}',
                              line=dict(color='green', width=1)),
                    row=1, col=1
                )
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['SMA_Slow'], name=f'SMA {slow_period}',
                              line=dict(color='red', width=1)),
                    row=1, col=1
                )
                
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['Strategy_Cum'], name='Strategy',
                              line=dict(color='green', width=2)),
                    row=2, col=1
                )
                fig.add_trace(
                    go.Scatter(x=df.index, y=df['BuyHold_Cum'], name='Buy & Hold',
                              line=dict(color='orange', width=2)),
                    row=2, col=1
                )
                
                fig.update_layout(height=800, showlegend=True, hovermode='x unified', template='plotly_white')
                fig.update_xaxes(title_text="Date", row=2, col=1)
                fig.update_yaxes(title_text="Price", row=1, col=1)
                fig.update_yaxes(title_text="Cumulative Return", row=2, col=1)
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Export
                st.subheader("💾 Export Results")
                csv = df.to_csv()
                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name=f"backtest_{ticker}_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv"
                )
                
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.exception(e)

else:
    st.info("""
    ### 👋 Welcome to Cloud Edition!
    
    **☁️ MongoDB Cloud Features:**
    - 🔍 Real-time search across 279+ tickers
    - ⚡ Fast query with database indexing
    - 🌐 Access from anywhere
    - 🔄 Easy to update and sync
    
    **How to use:**
    1. 🌍 Select market or search all
    2. 🔍 Type to search (live from cloud!)
    3. 👁️ Preview ticker info
    4. 🚀 Run backtest
    
    **Database Status:**
    """)
    
    try:
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("🇺🇸 US Stocks", db.count_tickers("US"))
        with col2:
            st.metric("🇮🇩 Indonesia", db.count_tickers("Indonesia"))
        with col3:
            st.metric("₿ Crypto", db.count_tickers("Crypto"))
        with col4:
            st.metric("📊 Total", db.count_tickers())
    except:
        st.error("Database connection error")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    ☁️ Powered by MongoDB Atlas | Made with ❤️ using Streamlit
</div>
""", unsafe_allow_html=True)
