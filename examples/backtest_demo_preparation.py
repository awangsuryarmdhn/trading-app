#!/usr/bin/env python3
"""
DEMO BACKTESTING - Simple Moving Average Crossover
Testing pada Saham Indonesia (BBCA.JK) menggunakan Backtesting.py

Strategy: Golden Cross / Death Cross
- BUY when fast MA crosses above slow MA
- SELL when fast MA crosses below slow MA
"""

import yfinance as yf
import pandas as pd
from datetime import datetime

print("=" * 80)
print("DEMO: Installing and Testing Backtesting Library")
print("=" * 80)

# Check if backtesting is installed
try:
    import backtesting
    print("✓ backtesting library already installed")
except ImportError:
    print("❌ backtesting not installed")
    print("\nTo install, run:")
    print("  pip install backtesting")
    print("\nThis demo will continue with data preparation...")

print("\n" + "=" * 80)
print("STEP 1: Download Historical Data for BCA (BBCA.JK)")
print("=" * 80)

# Download 3 years of data
ticker = 'BBCA.JK'
start_date = '2023-01-01'
end_date = '2026-03-27'

print(f"\nDownloading {ticker} from {start_date} to {end_date}...")
df = yf.download(ticker, start=start_date, end=end_date, progress=False)

print(f"✓ Downloaded {len(df)} days of data")
print(f"✓ Date range: {df.index[0].date()} to {df.index[-1].date()}")
print(f"\nData preview:")
print(df.tail())

# Save to CSV for future use
csv_filename = f'backtest_data_{ticker.replace(".", "_")}_{datetime.now().strftime("%Y%m%d")}.csv'
df.to_csv(csv_filename)
print(f"\n✓ Data saved to: {csv_filename}")

print("\n" + "=" * 80)
print("STEP 2: Strategy Definition")
print("=" * 80)
print("""
Strategy: Simple Moving Average Crossover
- Fast MA: 10 days
- Slow MA: 30 days
- Entry: When fast MA crosses above slow MA (Golden Cross)
- Exit: When fast MA crosses below slow MA (Death Cross)

Initial Capital: Rp 100,000,000
Commission: 0.1% per trade
""")

print("\n" + "=" * 80)
print("STEP 3: Calculate Indicators (Preview)")
print("=" * 80)

# Calculate simple moving averages for preview
df['SMA_10'] = df['Close'].rolling(window=10).mean()
df['SMA_30'] = df['Close'].rolling(window=30).mean()
df['Signal'] = 0
df.loc[df['SMA_10'] > df['SMA_30'], 'Signal'] = 1  # Buy signal
df.loc[df['SMA_10'] < df['SMA_30'], 'Signal'] = -1  # Sell signal

print("\nIndicators preview (last 10 days):")
preview = df[['Close', 'SMA_10', 'SMA_30', 'Signal']].tail(10)
print(preview)

# Count signals
buy_signals = len(df[df['Signal'].diff() == 2])  # Changed from -1 to 1
sell_signals = len(df[df['Signal'].diff() == -2])  # Changed from 1 to -1
print(f"\n✓ Buy signals generated: {buy_signals}")
print(f"✓ Sell signals generated: {sell_signals}")

print("\n" + "=" * 80)
print("STEP 4: Example Backtesting Code")
print("=" * 80)
print("""
Here's the complete code to run the backtest:

```python
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA
import pandas as pd

class SmaCrossStrategy(Strategy):
    # Parameters yang bisa di-optimize
    fast_period = 10
    slow_period = 30
    
    def init(self):
        # Initialize indicators
        close = self.data.Close
        self.sma_fast = self.I(SMA, close, self.fast_period)
        self.sma_slow = self.I(SMA, close, self.slow_period)
    
    def next(self):
        # Jika belum ada posisi dan terjadi golden cross
        if not self.position:
            if crossover(self.sma_fast, self.sma_slow):
                self.buy()
        
        # Jika ada posisi dan terjadi death cross
        else:
            if crossover(self.sma_slow, self.sma_fast):
                self.position.close()

# Load data
df = pd.read_csv('backtest_data_BBCA_JK_20260327.csv', 
                 index_col=0, parse_dates=True)

# Create backtest
bt = Backtest(df, SmaCrossStrategy, 
              cash=100_000_000,  # 100 juta IDR
              commission=0.001,   # 0.1% commission
              exclusive_orders=True)

# Run backtest
stats = bt.run()
print(stats)

# Show interactive plot
bt.plot()

# Optimize parameters
stats_opt = bt.optimize(
    fast_period=range(5, 20, 2),
    slow_period=range(20, 50, 5),
    maximize='Sharpe Ratio',
    constraint=lambda p: p.fast_period < p.slow_period
)
print(stats_opt)
```
""")

print("\n" + "=" * 80)
print("STEP 5: Key Metrics to Analyze")
print("=" * 80)
print("""
After running backtest, you'll get these metrics:

1. Return [%] - Total return percentage
2. Sharpe Ratio - Risk-adjusted return (higher is better, >1 is good)
3. Max Drawdown [%] - Largest peak-to-trough decline
4. Win Rate [%] - Percentage of winning trades
5. # Trades - Total number of trades executed
6. Avg Trade [%] - Average return per trade
7. Profit Factor - Gross profit / Gross loss (>1 is profitable)
8. Expectancy - Expected value per trade

GOOD STRATEGY INDICATORS:
✅ Sharpe Ratio > 1.0
✅ Max Drawdown < 20%
✅ Win Rate > 50%
✅ Profit Factor > 1.5
✅ Consistent returns over time
""")

print("\n" + "=" * 80)
print("STEP 6: Installation & Execution")
print("=" * 80)
print("""
To run the full backtest:

1. Install backtesting library:
   pip install backtesting

2. Run the backtest:
   python backtest_demo_full.py

3. The script will:
   ✓ Load historical data
   ✓ Run the strategy
   ✓ Show performance statistics
   ✓ Generate interactive HTML chart
   ✓ Optimize parameters for best performance

4. Open the HTML chart in browser to:
   - See buy/sell signals on price chart
   - View equity curve
   - Analyze drawdowns
   - Check individual trades
""")

print("\n" + "=" * 80)
print("✅ DEMO COMPLETE!")
print("=" * 80)
print(f"""
Next steps:
1. Install: pip install backtesting
2. Data ready: {csv_filename}
3. Try the example code above
4. Experiment with different parameters
5. Test on other stocks (BBRI.JK, TLKM.JK, etc.)

Happy Backtesting! 🚀
""")
