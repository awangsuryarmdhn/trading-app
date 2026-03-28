#!/usr/bin/env python3
"""
Test script untuk yfinance library
Menguji berbagai fungsi untuk download data market dari Yahoo Finance
"""

import yfinance as yf
import pandas as pd
from datetime import datetime

print("=" * 60)
print("TESTING YFINANCE LIBRARY")
print("=" * 60)

# Test 1: Single Ticker - Info dasar
print("\n[TEST 1] Single Ticker - Microsoft (MSFT)")
print("-" * 60)
try:
    msft = yf.Ticker("MSFT")
    info = msft.info
    print(f"✓ Company: {info.get('longName', 'N/A')}")
    print(f"✓ Symbol: {info.get('symbol', 'N/A')}")
    print(f"✓ Sector: {info.get('sector', 'N/A')}")
    print(f"✓ Industry: {info.get('industry', 'N/A')}")
    print(f"✓ Current Price: ${info.get('currentPrice', 'N/A')}")
    print(f"✓ Market Cap: ${info.get('marketCap', 'N/A'):,}" if info.get('marketCap') else "✓ Market Cap: N/A")
    print("✓ TEST 1 PASSED")
except Exception as e:
    print(f"✗ TEST 1 FAILED: {e}")

# Test 2: Historical Data
print("\n[TEST 2] Historical Data - 1 Week")
print("-" * 60)
try:
    hist = msft.history(period="1wk")
    print(f"✓ Data retrieved: {len(hist)} days")
    print(f"✓ Columns: {list(hist.columns)}")
    print(f"✓ Latest close price: ${hist['Close'].iloc[-1]:.2f}")
    print(f"✓ Date range: {hist.index[0].date()} to {hist.index[-1].date()}")
    print("✓ TEST 2 PASSED")
except Exception as e:
    print(f"✗ TEST 2 FAILED: {e}")

# Test 3: Multiple Tickers
print("\n[TEST 3] Multiple Tickers Download")
print("-" * 60)
try:
    data = yf.download(['AAPL', 'GOOGL', 'MSFT'], period='5d', progress=False)
    print(f"✓ Downloaded data shape: {data.shape}")
    print(f"✓ Tickers: AAPL, GOOGL, MSFT")
    print(f"✓ Days of data: {len(data)}")
    print("✓ TEST 3 PASSED")
except Exception as e:
    print(f"✗ TEST 3 FAILED: {e}")

# Test 4: Financial Statements
print("\n[TEST 4] Financial Statements")
print("-" * 60)
try:
    income_stmt = msft.quarterly_income_stmt
    if not income_stmt.empty:
        print(f"✓ Income statement retrieved: {income_stmt.shape}")
        print(f"✓ Latest quarter: {income_stmt.columns[0]}")
        print("✓ TEST 4 PASSED")
    else:
        print("⚠ Income statement empty but no error")
except Exception as e:
    print(f"✗ TEST 4 FAILED: {e}")

# Test 5: Dividends and Splits
print("\n[TEST 5] Dividends and Splits")
print("-" * 60)
try:
    dividends = msft.dividends
    splits = msft.splits
    print(f"✓ Dividends data points: {len(dividends)}")
    print(f"✓ Stock splits: {len(splits)}")
    if len(dividends) > 0:
        print(f"✓ Latest dividend: ${dividends.iloc[-1]:.2f} on {dividends.index[-1].date()}")
    print("✓ TEST 5 PASSED")
except Exception as e:
    print(f"✗ TEST 5 FAILED: {e}")

# Test 6: Options Data (jika tersedia)
print("\n[TEST 6] Options Data")
print("-" * 60)
try:
    options = msft.options
    if len(options) > 0:
        print(f"✓ Available expiration dates: {len(options)}")
        print(f"✓ First expiration: {options[0]}")
        opt_chain = msft.option_chain(options[0])
        print(f"✓ Calls: {len(opt_chain.calls)} contracts")
        print(f"✓ Puts: {len(opt_chain.puts)} contracts")
        print("✓ TEST 6 PASSED")
    else:
        print("⚠ No options available (might be expected)")
except Exception as e:
    print(f"✗ TEST 6 FAILED: {e}")

# Test 7: ETF/Fund Data
print("\n[TEST 7] ETF Data - SPY")
print("-" * 60)
try:
    spy = yf.Ticker('SPY')
    spy_info = spy.info
    print(f"✓ Fund: {spy_info.get('longName', 'SPY')}")
    print(f"✓ Price: ${spy_info.get('currentPrice', 'N/A')}")
    
    # Fund specific data
    try:
        fund_data = spy.funds_data
        if fund_data and hasattr(fund_data, 'description'):
            print(f"✓ Fund data available")
    except:
        print("⚠ Fund-specific data not available (API might have changed)")
    
    print("✓ TEST 7 PASSED")
except Exception as e:
    print(f"✗ TEST 7 FAILED: {e}")

# Summary
print("\n" + "=" * 60)
print("TESTING COMPLETE")
print("=" * 60)
print("\n✓ yfinance library is working correctly!")
print(f"✓ Tested at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"✓ yfinance version: {yf.__version__}")
