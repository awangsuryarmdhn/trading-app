#!/usr/bin/env python3
"""
READY-TO-RUN BACKTEST EXAMPLE
Strategi: Moving Average Crossover pada Saham BCA (BBCA.JK)

Prerequisites:
  pip install backtesting yfinance

Usage:
  python backtest_ready_to_run.py
"""

print("=" * 80)
print("BACKTESTING EXAMPLE - Moving Average Crossover Strategy")
print("Testing on: Bank Central Asia (BBCA.JK)")
print("=" * 80)

# Check dependencies
print("\nChecking dependencies...")
try:
    from backtesting import Backtest, Strategy
    from backtesting.lib import crossover
    from backtesting.test import SMA
    import pandas as pd
    print("✓ All dependencies installed")
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    print("\nPlease install:")
    print("  pip install backtesting yfinance pandas")
    exit(1)

print("\n" + "=" * 80)
print("STEP 1: Load Data")
print("=" * 80)

# Load the prepared data
try:
    df = pd.read_csv('backtest_data_BBCA_JK_20260327.csv', 
                     index_col=0, parse_dates=True)
    print(f"✓ Loaded {len(df)} days of historical data")
    print(f"✓ Date range: {df.index[0].date()} to {df.index[-1].date()}")
    print(f"\nData preview:")
    print(df.head())
except FileNotFoundError:
    print("❌ Data file not found!")
    print("\nPlease run first: python backtest_demo_preparation.py")
    exit(1)

print("\n" + "=" * 80)
print("STEP 2: Define Strategy")
print("=" * 80)

class SmaCrossStrategy(Strategy):
    """
    Simple Moving Average Crossover Strategy
    - Buy when fast MA crosses above slow MA (Golden Cross)
    - Sell when fast MA crosses below slow MA (Death Cross)
    """
    # Strategy parameters (can be optimized)
    fast_period = 10  # Fast moving average period
    slow_period = 30  # Slow moving average period
    
    def init(self):
        """Initialize indicators"""
        close = self.data.Close
        self.sma_fast = self.I(SMA, close, self.fast_period)
        self.sma_slow = self.I(SMA, close, self.slow_period)
    
    def next(self):
        """Execute on each bar"""
        # If we don't have a position and fast MA crosses above slow MA
        if not self.position:
            if crossover(self.sma_fast, self.sma_slow):
                self.buy()
                
        # If we have a position and fast MA crosses below slow MA
        else:
            if crossover(self.sma_slow, self.sma_fast):
                self.position.close()

print("""
Strategy: Moving Average Crossover
- Fast MA: 10 days
- Slow MA: 30 days
- Entry: Golden Cross (fast crosses above slow)
- Exit: Death Cross (fast crosses below slow)
""")

print("\n" + "=" * 80)
print("STEP 3: Configure Backtest")
print("=" * 80)

# Create backtest instance
bt = Backtest(
    df, 
    SmaCrossStrategy,
    cash=100_000_000,        # Initial capital: Rp 100 juta
    commission=0.001,         # Commission: 0.1% per trade
    exclusive_orders=True     # Only one order at a time
)

print("""
Backtest Configuration:
- Initial Capital: Rp 100,000,000
- Commission: 0.1% per trade
- Position Sizing: 100% of capital
- Order Type: Market orders
""")

print("\n" + "=" * 80)
print("STEP 4: Run Backtest")
print("=" * 80)

print("\nRunning backtest...")
stats = bt.run()

print("\n✓ Backtest complete!")

print("\n" + "=" * 80)
print("RESULTS - Performance Statistics")
print("=" * 80)

# Display key metrics
print(f"""
OVERALL PERFORMANCE:
  Return:              {stats['Return [%]']:.2f}%
  Buy & Hold Return:   {stats['Buy & Hold Return [%]']:.2f}%
  
RISK METRICS:
  Sharpe Ratio:        {stats['Sharpe Ratio']:.2f}
  Max Drawdown:        {stats['Max. Drawdown [%]']:.2f}%
  
TRADE STATISTICS:
  Total Trades:        {stats['# Trades']}
  Win Rate:            {stats['Win Rate [%]']:.2f}%
  Best Trade:          {stats['Best Trade [%]']:.2f}%
  Worst Trade:         {stats['Worst Trade [%]']:.2f}%
  Avg Trade:           {stats['Avg. Trade [%]']:.2f}%
  
VALUE:
  Final Equity:        Rp {stats['Equity Final [$]']:,.0f}
  Peak Equity:         Rp {stats['Equity Peak [$]']:,.0f}
""")

# Interpretation
print("\n" + "=" * 80)
print("INTERPRETATION")
print("=" * 80)

sharpe = stats['Sharpe Ratio']
win_rate = stats['Win Rate [%]']
max_dd = abs(stats['Max. Drawdown [%]'])

print("\nStrategy Quality Assessment:")

# Sharpe Ratio
if sharpe > 2:
    print(f"  ✅ Sharpe Ratio ({sharpe:.2f}): Excellent - Very good risk-adjusted returns")
elif sharpe > 1:
    print(f"  ✅ Sharpe Ratio ({sharpe:.2f}): Good - Acceptable risk-adjusted returns")
elif sharpe > 0:
    print(f"  ⚠️  Sharpe Ratio ({sharpe:.2f}): Poor - Low risk-adjusted returns")
else:
    print(f"  ❌ Sharpe Ratio ({sharpe:.2f}): Bad - Negative risk-adjusted returns")

# Win Rate
if win_rate >= 60:
    print(f"  ✅ Win Rate ({win_rate:.1f}%): Excellent")
elif win_rate >= 50:
    print(f"  ✅ Win Rate ({win_rate:.1f}%): Good")
else:
    print(f"  ⚠️  Win Rate ({win_rate:.1f}%): Needs improvement")

# Max Drawdown
if max_dd < 10:
    print(f"  ✅ Max Drawdown ({max_dd:.1f}%): Excellent - Low risk")
elif max_dd < 20:
    print(f"  ✅ Max Drawdown ({max_dd:.1f}%): Acceptable")
elif max_dd < 30:
    print(f"  ⚠️  Max Drawdown ({max_dd:.1f}%): High risk")
else:
    print(f"  ❌ Max Drawdown ({max_dd:.1f}%): Very high risk")

print("\n" + "=" * 80)
print("STEP 5: Optimization (Optional)")
print("=" * 80)

print("\nWould you like to optimize parameters? This may take a few minutes...")
print("Optimization will test different combinations of fast/slow periods.")
print("\nTo run optimization, uncomment the code below and re-run:\n")

print("""# Optimize parameters
# stats_opt = bt.optimize(
#     fast_period=range(5, 20, 2),
#     slow_period=range(20, 50, 5),
#     maximize='Sharpe Ratio',
#     constraint=lambda p: p.fast_period < p.slow_period
# )
# print(stats_opt)
""")

print("\n" + "=" * 80)
print("STEP 6: View Interactive Chart")
print("=" * 80)

print("""
To view the interactive chart with buy/sell signals:
  
  1. Uncomment the line below
  2. Re-run the script
  3. A browser window will open with the chart

# bt.plot()

The chart will show:
- Price action with moving averages
- Buy/sell signals marked on chart
- Equity curve
- Drawdown chart
- Trade details
""")

print("\n" + "=" * 80)
print("✅ BACKTEST COMPLETE!")
print("=" * 80)

print(f"""
Summary:
- Strategy tested: Moving Average Crossover ({stats['# Trades']} trades)
- Performance: {stats['Return [%]']:.2f}% vs Buy & Hold: {stats['Buy & Hold Return [%]']:.2f}%
- Risk-Adjusted: Sharpe Ratio = {stats['Sharpe Ratio']:.2f}

Next steps:
1. Uncomment bt.plot() to see interactive chart
2. Try optimizing parameters
3. Test on other stocks (BBRI.JK, TLKM.JK, etc.)
4. Experiment with different strategies
5. Paper trade before going live!

Happy Trading! 🚀📈
""")

# Uncomment to show plot
# bt.plot()

# Uncomment to run optimization
# print("\nRunning optimization...")
# stats_opt = bt.optimize(
#     fast_period=range(5, 20, 2),
#     slow_period=range(20, 50, 5),
#     maximize='Sharpe Ratio',
#     constraint=lambda p: p.fast_period < p.slow_period,
#     return_heatmap=False
# )
# print("\nOptimized Results:")
# print(stats_opt)
