# 🔄 BACKTESTING LIBRARIES - COMPREHENSIVE GUIDE
# Library untuk Simulasi & Replikasi Pergerakan Market

"""
Panduan lengkap library backtesting untuk trading strategies
dengan contoh implementasi untuk Indonesia Stocks, Crypto, dan US Stocks
"""

# ============================================================================
# 1. BACKTRADER - Most Popular & Feature-Rich
# ============================================================================
print("=" * 80)
print("1. BACKTRADER - Most Popular Framework")
print("=" * 80)
print("""
Kelebihan:
✅ Paling mature dan feature-rich
✅ Support banyak data feeds (Yahoo, IB, CSV, pandas)
✅ Built-in indicators (200+ technical indicators)
✅ Support multiple timeframes
✅ Live trading support
✅ Portfolio optimization
✅ Dokumentasi lengkap

Install: pip install backtrader

GitHub: https://github.com/mtrader/backtrader
Docs: https://www.backtrader.com/

Rating: ⭐⭐⭐⭐⭐ (5/5)
""")

print("\nCONTOH KODE BACKTRADER:")
print("-" * 80)
print("""
import backtrader as bt
import yfinance as yf

class SmaCross(bt.Strategy):
    params = (('fast', 10), ('slow', 30),)
    
    def __init__(self):
        self.sma_fast = bt.indicators.SMA(period=self.params.fast)
        self.sma_slow = bt.indicators.SMA(period=self.params.slow)
        self.crossover = bt.indicators.CrossOver(self.sma_fast, self.sma_slow)
    
    def next(self):
        if not self.position:  # Tidak ada posisi
            if self.crossover > 0:  # Fast MA crosses above Slow MA
                self.buy()
        else:
            if self.crossover < 0:  # Fast MA crosses below Slow MA
                self.sell()

# Setup cerebro engine
cerebro = bt.Cerebro()
cerebro.addstrategy(SmaCross)

# Load data dari yfinance
data = bt.feeds.PandasData(dataname=yf.download('BBCA.JK', '2023-01-01', '2026-03-27'))
cerebro.adddata(data)

# Set initial cash dan commission
cerebro.broker.setcash(100000000.0)  # 100 juta IDR
cerebro.broker.setcommission(commission=0.001)  # 0.1% commission

# Run backtest
print(f'Starting Portfolio Value: {cerebro.broker.getvalue():.2f}')
cerebro.run()
print(f'Final Portfolio Value: {cerebro.broker.getvalue():.2f}')

# Plot results
cerebro.plot()
""")

# ============================================================================
# 2. BACKTESTING.PY - Modern & Simple
# ============================================================================
print("\n\n" + "=" * 80)
print("2. BACKTESTING.PY - Modern & Pythonic")
print("=" * 80)
print("""
Kelebihan:
✅ Syntax modern dan pythonic
✅ Interactive HTML reports
✅ Parameter optimization built-in
✅ Fast execution
✅ Clean API
✅ Great for beginners

Install: pip install backtesting

GitHub: https://github.com/kernc/backtesting.py
Docs: https://kernc.github.io/backtesting.py/

Rating: ⭐⭐⭐⭐⭐ (5/5) - RECOMMENDED untuk pemula
""")

print("\nCONTOH KODE BACKTESTING.PY:")
print("-" * 80)
print("""
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA
import yfinance as yf

class SmaCross(Strategy):
    fast_period = 10
    slow_period = 30
    
    def init(self):
        self.sma_fast = self.I(SMA, self.data.Close, self.fast_period)
        self.sma_slow = self.I(SMA, self.data.Close, self.slow_period)
    
    def next(self):
        if crossover(self.sma_fast, self.sma_slow):
            self.buy()
        elif crossover(self.sma_slow, self.sma_fast):
            self.position.close()

# Download data
df = yf.download('BBCA.JK', '2023-01-01', '2026-03-27')

# Run backtest
bt = Backtest(df, SmaCross, cash=100_000_000, commission=.001)
stats = bt.run()
print(stats)

# Show interactive chart
bt.plot()

# Optimize parameters
stats = bt.optimize(fast_period=range(5, 20, 5),
                   slow_period=range(20, 50, 5),
                   maximize='Sharpe Ratio')
print(stats)
""")

# ============================================================================
# 3. VECTORBT - Ultra Fast Vectorized Backtesting
# ============================================================================
print("\n\n" + "=" * 80)
print("3. VECTORBT - Ultra Fast Vectorized")
print("=" * 80)
print("""
Kelebihan:
✅ EXTREMELY FAST (vectorized operations)
✅ Support portfolio optimization
✅ Built-in indicators
✅ Great for parameter sweeps
✅ Interactive visualizations
✅ Support multiple assets

Install: pip install vectorbt

GitHub: https://github.com/polakowo/vectorbt
Docs: https://vectorbt.dev/

Rating: ⭐⭐⭐⭐⭐ (5/5) - BEST untuk large-scale testing
""")

print("\nCONTOH KODE VECTORBT:")
print("-" * 80)
print("""
import vectorbt as vbt
import yfinance as yf

# Download data
df = yf.download(['BBCA.JK', 'BBRI.JK', 'TLKM.JK'], '2023-01-01', '2026-03-27')['Close']

# Calculate indicators
fast_ma = vbt.MA.run(df, 10)
slow_ma = vbt.MA.run(df, 30)

# Generate signals
entries = fast_ma.ma_crossed_above(slow_ma)
exits = fast_ma.ma_crossed_below(slow_ma)

# Run backtest untuk multiple assets
pf = vbt.Portfolio.from_signals(df, entries, exits, 
                                init_cash=100_000_000,
                                fees=0.001)

# Show statistics
print(pf.stats())
print(f"Total Return: {pf.total_return()}")
print(f"Sharpe Ratio: {pf.sharpe_ratio()}")

# Plot
pf.plot().show()
""")

# ============================================================================
# 4. ZIPLINE - Institutional Grade
# ============================================================================
print("\n\n" + "=" * 80)
print("4. ZIPLINE - Institutional Grade (Quantopian)")
print("=" * 80)
print("""
Kelebihan:
✅ Used by Quantopian (professional platform)
✅ Event-driven architecture
✅ Support pipeline API
✅ Built for institutional use
✅ Support live trading

Kekurangan:
⚠️ Setup lebih kompleks
⚠️ Development slower (legacy)

Install: pip install zipline-reloaded

GitHub: https://github.com/stefan-jansen/zipline-reloaded
Docs: https://zipline.ml4trading.io/

Rating: ⭐⭐⭐⭐ (4/5) - Untuk advanced users
""")

# ============================================================================
# 5. PYALGOTRADE - Simple & Clean
# ============================================================================
print("\n\n" + "=" * 80)
print("5. PYALGOTRADE - Simple & Clean")
print("=" * 80)
print("""
Kelebihan:
✅ Simple dan mudah dipelajari
✅ Good documentation
✅ Support technical analysis
✅ Event-driven

Kekurangan:
⚠️ Development not active
⚠️ Fewer features

Install: pip install pyalgotrade

GitHub: https://github.com/gbeced/pyalgotrade
Docs: https://gbeced.github.io/pyalgotrade/

Rating: ⭐⭐⭐ (3/5)
""")

# ============================================================================
# 6. BT - Flexible Backtesting
# ============================================================================
print("\n\n" + "=" * 80)
print("6. BT - Flexible Backtesting Framework")
print("=" * 80)
print("""
Kelebihan:
✅ Flexible tree structure
✅ Good for complex strategies
✅ Support portfolio rebalancing
✅ Clean code

Install: pip install bt

GitHub: https://github.com/pmorissette/bt
Docs: https://pmorissette.github.io/bt/

Rating: ⭐⭐⭐⭐ (4/5)
""")

# ============================================================================
# COMPARISON TABLE
# ============================================================================
print("\n\n" + "=" * 80)
print("📊 COMPARISON TABLE")
print("=" * 80)
print("""
Library          Speed    Ease of Use   Features   Live Trading   Recommendation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Backtrader       ★★★★     ★★★          ★★★★★      ✅            Best Overall
Backtesting.py   ★★★★     ★★★★★        ★★★★       ❌            Best for Beginners
VectorBT         ★★★★★    ★★★★         ★★★★★      ❌            Best for Speed
Zipline          ★★★      ★★           ★★★★★      ✅            Advanced Users
PyAlgoTrade      ★★★      ★★★★         ★★★        ✅            Simple Projects
BT               ★★★★     ★★★          ★★★★       ❌            Complex Portfolios
""")

# ============================================================================
# RECOMMENDATIONS BY USE CASE
# ============================================================================
print("\n" + "=" * 80)
print("🎯 RECOMMENDATIONS BY USE CASE")
print("=" * 80)
print("""
1. PEMULA / LEARNING
   → Backtesting.py
   Alasan: Syntax paling mudah, interactive reports, optimization built-in

2. SPEED & LARGE DATASETS
   → VectorBT
   Alasan: Vectorized operations, test ratusan parameters dalam hitungan detik

3. PRODUCTION / LIVE TRADING
   → Backtrader
   Alasan: Most mature, live trading support, comprehensive features

4. PORTFOLIO OPTIMIZATION
   → VectorBT atau Backtrader
   Alasan: Built-in portfolio optimization tools

5. RESEARCH / INSTITUTIONAL
   → Zipline
   Alasan: Used by professionals, pipeline API for factor research

6. CRYPTO TRADING
   → Backtrader atau Backtesting.py
   Alasan: Support untuk crypto exchanges, real-time data
""")

# ============================================================================
# IMPORTANT CONCEPTS
# ============================================================================
print("\n" + "=" * 80)
print("📚 IMPORTANT BACKTESTING CONCEPTS")
print("=" * 80)
print("""
1. OVERFITTING ⚠️
   - Jangan over-optimize pada historical data
   - Use walk-forward analysis
   - Test on out-of-sample data

2. LOOK-AHEAD BIAS ⚠️
   - Pastikan tidak menggunakan future data
   - Use proper time indexing
   - Be careful with indicators

3. SURVIVORSHIP BIAS ⚠️
   - Include delisted stocks in backtest
   - Account for market changes

4. TRANSACTION COSTS
   - Always include commission/fees
   - Consider slippage
   - Account for spread

5. POSITION SIZING
   - Risk management crucial
   - Use proper capital allocation
   - Consider max drawdown

6. METRICS TO TRACK
   - Total Return
   - Sharpe Ratio (risk-adjusted return)
   - Max Drawdown
   - Win Rate
   - Profit Factor
   - Calmar Ratio
""")

# ============================================================================
# NEXT STEPS
# ============================================================================
print("\n" + "=" * 80)
print("🚀 NEXT STEPS")
print("=" * 80)
print("""
1. Install library pilihan Anda:
   pip install backtrader
   pip install backtesting
   pip install vectorbt

2. Combine dengan yfinance untuk data:
   - Historical OHLC data
   - Multiple timeframes
   - Multiple assets

3. Start simple:
   - Test moving average crossover
   - Then add complexity
   - Track metrics

4. Validate strategy:
   - Out-of-sample testing
   - Walk-forward analysis
   - Paper trading before live

5. Resources untuk belajar:
   - QuantStart.com
   - Quantopian archives
   - YouTube: Part Time Larry, Algovibes
   - Books: "Algorithmic Trading" by Ernest Chan
""")

print("\n" + "=" * 80)
print("✅ Guide complete! Ready to start backtesting?")
print("=" * 80)
