# 🔄 BACKTESTING LIBRARIES - Complete Guide

## 📚 Apa itu Backtesting?

**Backtesting** adalah proses testing strategi trading menggunakan data historis untuk melihat bagaimana performa strategi tersebut di masa lalu. Ini membantu Anda:

- ✅ Validasi strategi sebelum risiko uang real
- ✅ Optimize parameter untuk performa terbaik
- ✅ Understand risk/reward profile
- ✅ Identifikasi kelemahan strategi
- ✅ Build confidence dalam sistem trading

---

## 🏆 TOP 3 RECOMMENDED LIBRARIES

### 1. 🥇 **Backtesting.py** - BEST untuk Pemula

```bash
pip install backtesting
```

**Kenapa Backtesting.py?**
- ✅ Syntax paling mudah & modern
- ✅ Interactive HTML reports dengan charts
- ✅ Built-in parameter optimization
- ✅ Dokumentasi excellent
- ✅ Fast execution

**Contoh Code:**
```python
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA
import yfinance as yf

class SmaCross(Strategy):
    fast = 10
    slow = 30
    
    def init(self):
        self.sma1 = self.I(SMA, self.data.Close, self.fast)
        self.sma2 = self.I(SMA, self.data.Close, self.slow)
    
    def next(self):
        if crossover(self.sma1, self.sma2):
            self.buy()
        elif crossover(self.sma2, self.sma1):
            self.position.close()

# Download data
df = yf.download('BBCA.JK', '2023-01-01', '2026-03-27')

# Run backtest
bt = Backtest(df, SmaCross, cash=100_000_000, commission=.001)
stats = bt.run()
print(stats)
bt.plot()  # Interactive chart!
```

**Rating:** ⭐⭐⭐⭐⭐ (5/5)

---

### 2. 🥈 **Backtrader** - BEST untuk Production

```bash
pip install backtrader
```

**Kenapa Backtrader?**
- ✅ Most mature & battle-tested
- ✅ 200+ built-in indicators
- ✅ Support live trading
- ✅ Multiple data feeds
- ✅ Portfolio management
- ✅ Comprehensive features

**Contoh Code:**
```python
import backtrader as bt
import yfinance as yf

class SmaCross(bt.Strategy):
    params = (('fast', 10), ('slow', 30),)
    
    def __init__(self):
        self.sma1 = bt.indicators.SMA(period=self.p.fast)
        self.sma2 = bt.indicators.SMA(period=self.p.slow)
        self.cross = bt.indicators.CrossOver(self.sma1, self.sma2)
    
    def next(self):
        if not self.position and self.cross > 0:
            self.buy()
        elif self.position and self.cross < 0:
            self.sell()

cerebro = bt.Cerebro()
cerebro.addstrategy(SmaCross)

data = bt.feeds.PandasData(dataname=yf.download('BBCA.JK', '2023-01-01', '2026-03-27'))
cerebro.adddata(data)
cerebro.broker.setcash(100_000_000)
cerebro.broker.setcommission(commission=0.001)

print(f'Start: {cerebro.broker.getvalue():,.0f}')
cerebro.run()
print(f'Final: {cerebro.broker.getvalue():,.0f}')
cerebro.plot()
```

**Rating:** ⭐⭐⭐⭐⭐ (5/5)

---

### 3. 🥉 **VectorBT** - BEST untuk Speed

```bash
pip install vectorbt
```

**Kenapa VectorBT?**
- ✅ EXTREMELY FAST (vectorized)
- ✅ Test ratusan parameters dalam detik
- ✅ Portfolio optimization
- ✅ Multiple assets support
- ✅ Interactive visualizations

**Contoh Code:**
```python
import vectorbt as vbt
import yfinance as yf

# Download data
df = yf.download(['BBCA.JK', 'BBRI.JK'], '2023-01-01', '2026-03-27')['Close']

# Calculate indicators
fast_ma = vbt.MA.run(df, 10)
slow_ma = vbt.MA.run(df, 30)

# Signals
entries = fast_ma.ma_crossed_above(slow_ma)
exits = fast_ma.ma_crossed_below(slow_ma)

# Backtest
pf = vbt.Portfolio.from_signals(df, entries, exits, 
                                init_cash=100_000_000, fees=0.001)
print(pf.stats())
pf.plot().show()
```

**Rating:** ⭐⭐⭐⭐⭐ (5/5)

---

## 📊 Comparison Table

| Feature | Backtesting.py | Backtrader | VectorBT |
|---------|---------------|------------|----------|
| **Ease of Use** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Speed** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Features** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Live Trading** | ❌ | ✅ | ❌ |
| **Optimization** | ✅ Built-in | ✅ Manual | ✅ Built-in |
| **Visualization** | ✅ Interactive | ✅ Static | ✅ Interactive |
| **Learning Curve** | Easy | Medium | Medium |
| **Best For** | Beginners | Production | Large-scale |

---

## 🎯 Which One to Choose?

### Choose **Backtesting.py** if:
- 🎓 You're just starting with backtesting
- 🚀 You want quick results with minimal code
- 📊 You love interactive HTML reports
- 🔧 You want easy parameter optimization

### Choose **Backtrader** if:
- 🏢 You're building production systems
- 📈 You need live trading capabilities
- 🛠️ You want maximum flexibility
- 📚 You have time to learn complex API

### Choose **VectorBT** if:
- ⚡ Speed is your priority
- 🔬 You're testing hundreds of parameters
- 📊 You're managing portfolio of assets
- 💻 You're comfortable with vectorized operations

---

## 🚀 Quick Start Guide

### 1. Install yfinance + backtesting library

```bash
pip install yfinance backtesting
```

### 2. Download Data

```python
import yfinance as yf

# Indonesian Stock
df = yf.download('BBCA.JK', '2023-01-01', '2026-03-27')

# US Stock
df = yf.download('AAPL', '2023-01-01', '2026-03-27')

# Crypto
df = yf.download('BTC-USD', '2023-01-01', '2026-03-27')
```

### 3. Create Simple Strategy

```python
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA

class GoldenCross(Strategy):
    def init(self):
        self.sma50 = self.I(SMA, self.data.Close, 50)
        self.sma200 = self.I(SMA, self.data.Close, 200)
    
    def next(self):
        if crossover(self.sma50, self.sma200):
            self.buy()
        elif crossover(self.sma200, self.sma50):
            self.position.close()
```

### 4. Run Backtest

```python
bt = Backtest(df, GoldenCross, cash=100_000_000, commission=.001)
stats = bt.run()
print(stats)
bt.plot()
```

### 5. Optimize Parameters

```python
stats = bt.optimize(
    fast_period=range(20, 80, 10),
    slow_period=range(100, 250, 25),
    maximize='Sharpe Ratio'
)
```

---

## 📈 Key Metrics Explained

| Metric | What It Means | Good Value |
|--------|---------------|------------|
| **Return %** | Total profit/loss | Positive |
| **Sharpe Ratio** | Risk-adjusted return | > 1.0 |
| **Max Drawdown %** | Biggest loss from peak | < 20% |
| **Win Rate %** | % of winning trades | > 50% |
| **Profit Factor** | Gross profit / Gross loss | > 1.5 |
| **# Trades** | Total trades executed | Enough data |
| **Avg Trade %** | Average return per trade | Positive |

---

## ⚠️ Common Pitfalls

### 1. **Overfitting** 🚫
❌ Don't optimize too much on historical data
✅ Use walk-forward analysis & out-of-sample testing

### 2. **Look-Ahead Bias** 🚫
❌ Don't use future data in calculations
✅ Ensure indicators only use past data

### 3. **Survivorship Bias** 🚫
❌ Don't test only on current stocks
✅ Include delisted stocks in your universe

### 4. **Ignoring Costs** 🚫
❌ Don't forget commission & slippage
✅ Always include realistic transaction costs

### 5. **Cherry Picking** 🚫
❌ Don't show only best results
✅ Report all tests, including failures

---

## 🎓 Learning Resources

### Documentation
- **Backtesting.py**: https://kernc.github.io/backtesting.py/
- **Backtrader**: https://www.backtrader.com/
- **VectorBT**: https://vectorbt.dev/

### Books
- "Algorithmic Trading" by Ernest Chan
- "Quantitative Trading" by Ernest Chan
- "Advances in Financial Machine Learning" by Marcos López de Prado

### YouTube Channels
- Part Time Larry
- Algovibes
- Quantopian Archives

### Websites
- QuantStart.com
- QuantConnect.com
- Investopedia (backtesting section)

---

## 💡 Example Strategies to Try

1. **Moving Average Crossover**
   - Simple, good for trending markets
   - Try: 10/30, 50/200 periods

2. **RSI Mean Reversion**
   - Buy oversold, sell overbought
   - Try: RSI < 30 buy, > 70 sell

3. **Bollinger Bands**
   - Buy at lower band, sell at upper
   - Works in ranging markets

4. **MACD Strategy**
   - Buy on MACD crossover
   - Classic momentum indicator

5. **Breakout Strategy**
   - Buy on new highs
   - Requires good risk management

---

## 📁 Files in This Package

```
✓ backtesting_libraries_guide.py - Complete library overview
✓ backtest_demo_preparation.py - Step-by-step demo
✓ backtest_data_BBCA_JK_20260327.csv - Sample data (BCA 3 years)
✓ README_BACKTESTING.md - This file
```

---

## 🎯 Next Steps

1. ✅ Install library: `pip install backtesting`
2. ✅ Try example code above
3. ✅ Test with sample data provided
4. ✅ Modify parameters and observe results
5. ✅ Create your own strategy
6. ✅ Backtest on multiple assets
7. ✅ Optimize and validate
8. ✅ Paper trade before live!

---

## ⚡ Quick Command Reference

```bash
# Install libraries
pip install yfinance backtesting backtrader vectorbt

# Run examples
python backtesting_libraries_guide.py
python backtest_demo_preparation.py

# Create your own strategy
# 1. Copy example code
# 2. Modify strategy logic
# 3. Test with different data
# 4. Optimize parameters
# 5. Validate results
```

---

**Remember:** Past performance doesn't guarantee future results. Always paper trade before risking real money! 💰

**Good luck with your backtesting journey!** 🚀📈

---

*Last Updated: 2026-03-27*  
*Python: 3.14.2*  
*yfinance: 1.2.0*
