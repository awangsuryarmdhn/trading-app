#!/usr/bin/env python3
"""
Comprehensive Market Testing: Indonesia Stocks, Crypto, and US Stocks
Export results to CSV and detailed text report
"""

import yfinance as yf
import pandas as pd
from datetime import datetime
import json

print("=" * 80)
print("COMPREHENSIVE MARKET DATA TESTING")
print("Testing: Indonesia Stocks | Cryptocurrency | US Stocks")
print("=" * 80)

# Data containers
results = {
    'indonesia': [],
    'crypto': [],
    'us_stocks': []
}

detailed_report = []

def test_ticker(symbol, name, category):
    """Test a single ticker and return results"""
    print(f"\nTesting {name} ({symbol})...", end=" ")
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        hist = ticker.history(period="5d")
        
        if hist.empty:
            print("❌ No data")
            return None
        
        result = {
            'Symbol': symbol,
            'Name': name,
            'Category': category,
            'Current_Price': info.get('currentPrice', hist['Close'].iloc[-1] if not hist.empty else 'N/A'),
            'Previous_Close': info.get('previousClose', 'N/A'),
            'Open': info.get('open', 'N/A'),
            'Day_High': info.get('dayHigh', 'N/A'),
            'Day_Low': info.get('dayLow', 'N/A'),
            'Volume': info.get('volume', 'N/A'),
            'Market_Cap': info.get('marketCap', 'N/A'),
            '52W_High': info.get('fiftyTwoWeekHigh', 'N/A'),
            '52W_Low': info.get('fiftyTwoWeekLow', 'N/A'),
            'Currency': info.get('currency', 'N/A'),
            'Exchange': info.get('exchange', 'N/A'),
            'Data_Points_5d': len(hist),
            'Latest_Date': hist.index[-1].strftime('%Y-%m-%d') if not hist.empty else 'N/A',
            'Status': 'SUCCESS'
        }
        
        print("✓")
        return result
    except Exception as e:
        print(f"❌ ({str(e)[:50]})")
        return {
            'Symbol': symbol,
            'Name': name,
            'Category': category,
            'Status': f'FAILED: {str(e)[:100]}'
        }

# ============================================================================
# INDONESIA STOCKS (Bursa Efek Indonesia)
# ============================================================================
print("\n" + "=" * 80)
print("TESTING INDONESIAN STOCKS (BEI/IDX)")
print("=" * 80)

indonesia_stocks = [
    ('BBCA.JK', 'Bank Central Asia (BCA)'),
    ('BBRI.JK', 'Bank Rakyat Indonesia (BRI)'),
    ('BMRI.JK', 'Bank Mandiri'),
    ('TLKM.JK', 'Telkom Indonesia'),
    ('ASII.JK', 'Astra International'),
    ('UNVR.JK', 'Unilever Indonesia'),
    ('BBNI.JK', 'Bank Negara Indonesia (BNI)'),
    ('GOTO.JK', 'GoTo Gojek Tokopedia'),
    ('AMMN.JK', 'Amman Mineral'),
    ('ADRO.JK', 'Adaro Energy'),
]

for symbol, name in indonesia_stocks:
    result = test_ticker(symbol, name, 'Indonesia')
    if result:
        results['indonesia'].append(result)

# ============================================================================
# CRYPTOCURRENCY
# ============================================================================
print("\n" + "=" * 80)
print("TESTING CRYPTOCURRENCY")
print("=" * 80)

crypto_list = [
    ('BTC-USD', 'Bitcoin'),
    ('ETH-USD', 'Ethereum'),
    ('BNB-USD', 'Binance Coin'),
    ('XRP-USD', 'Ripple'),
    ('ADA-USD', 'Cardano'),
    ('SOL-USD', 'Solana'),
    ('DOGE-USD', 'Dogecoin'),
    ('MATIC-USD', 'Polygon'),
    ('DOT-USD', 'Polkadot'),
    ('AVAX-USD', 'Avalanche'),
]

for symbol, name in crypto_list:
    result = test_ticker(symbol, name, 'Crypto')
    if result:
        results['crypto'].append(result)

# ============================================================================
# US STOCKS
# ============================================================================
print("\n" + "=" * 80)
print("TESTING US STOCKS")
print("=" * 80)

us_stocks = [
    ('AAPL', 'Apple Inc.'),
    ('MSFT', 'Microsoft Corporation'),
    ('GOOGL', 'Alphabet (Google)'),
    ('AMZN', 'Amazon.com Inc.'),
    ('NVDA', 'NVIDIA Corporation'),
    ('TSLA', 'Tesla Inc.'),
    ('META', 'Meta Platforms (Facebook)'),
    ('BRK-B', 'Berkshire Hathaway'),
    ('JPM', 'JPMorgan Chase'),
    ('V', 'Visa Inc.'),
]

for symbol, name in us_stocks:
    result = test_ticker(symbol, name, 'US Stock')
    if result:
        results['us_stocks'].append(result)

# ============================================================================
# EXPORT RESULTS
# ============================================================================
print("\n" + "=" * 80)
print("EXPORTING RESULTS")
print("=" * 80)

# Combine all results
all_results = results['indonesia'] + results['crypto'] + results['us_stocks']
df_all = pd.DataFrame(all_results)

# Export to CSV
csv_filename = f'market_test_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
df_all.to_csv(csv_filename, index=False)
print(f"✓ CSV exported: {csv_filename}")

# Export separate CSVs
for category in ['indonesia', 'crypto', 'us_stocks']:
    if results[category]:
        df_category = pd.DataFrame(results[category])
        cat_filename = f'{category}_test_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        df_category.to_csv(cat_filename, index=False)
        print(f"✓ {category.upper()} CSV: {cat_filename}")

# ============================================================================
# DETAILED TEXT REPORT
# ============================================================================
report_filename = f'market_test_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
with open(report_filename, 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("COMPREHENSIVE MARKET DATA TEST REPORT\n")
    f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("=" * 80 + "\n\n")
    
    # Summary
    f.write("SUMMARY\n")
    f.write("-" * 80 + "\n")
    indonesia_success = sum(1 for r in results['indonesia'] if r.get('Status') == 'SUCCESS')
    crypto_success = sum(1 for r in results['crypto'] if r.get('Status') == 'SUCCESS')
    us_success = sum(1 for r in results['us_stocks'] if r.get('Status') == 'SUCCESS')
    
    f.write(f"Indonesia Stocks: {indonesia_success}/{len(results['indonesia'])} successful\n")
    f.write(f"Cryptocurrency:   {crypto_success}/{len(results['crypto'])} successful\n")
    f.write(f"US Stocks:        {us_success}/{len(results['us_stocks'])} successful\n")
    f.write(f"TOTAL:            {indonesia_success + crypto_success + us_success}/{len(all_results)} successful\n\n")
    
    # Detailed results by category
    for category_name, category_key in [('INDONESIAN STOCKS', 'indonesia'), 
                                         ('CRYPTOCURRENCY', 'crypto'), 
                                         ('US STOCKS', 'us_stocks')]:
        f.write("=" * 80 + "\n")
        f.write(f"{category_name}\n")
        f.write("=" * 80 + "\n\n")
        
        for result in results[category_key]:
            f.write(f"Symbol: {result['Symbol']}\n")
            f.write(f"Name: {result['Name']}\n")
            f.write(f"Status: {result.get('Status', 'UNKNOWN')}\n")
            
            if result.get('Status') == 'SUCCESS':
                f.write(f"Current Price: {result.get('Current_Price', 'N/A')}\n")
                f.write(f"Currency: {result.get('Currency', 'N/A')}\n")
                f.write(f"Exchange: {result.get('Exchange', 'N/A')}\n")
                f.write(f"Volume: {result.get('Volume', 'N/A')}\n")
                f.write(f"Market Cap: {result.get('Market_Cap', 'N/A')}\n")
                f.write(f"52W High: {result.get('52W_High', 'N/A')}\n")
                f.write(f"52W Low: {result.get('52W_Low', 'N/A')}\n")
                f.write(f"Data Available: {result.get('Data_Points_5d', 0)} days (latest: {result.get('Latest_Date', 'N/A')})\n")
            
            f.write("-" * 80 + "\n\n")

print(f"✓ Detailed report: {report_filename}")

# ============================================================================
# STATISTICS
# ============================================================================
print("\n" + "=" * 80)
print("TEST STATISTICS")
print("=" * 80)
print(f"Indonesia Stocks: {indonesia_success}/{len(results['indonesia'])} successful ({indonesia_success/len(results['indonesia'])*100:.1f}%)")
print(f"Cryptocurrency:   {crypto_success}/{len(results['crypto'])} successful ({crypto_success/len(results['crypto'])*100:.1f}%)")
print(f"US Stocks:        {us_success}/{len(results['us_stocks'])} successful ({us_success/len(results['us_stocks'])*100:.1f}%)")
print(f"TOTAL:            {indonesia_success + crypto_success + us_success}/{len(all_results)} successful")

# ============================================================================
# SAMPLE DATA PREVIEW
# ============================================================================
print("\n" + "=" * 80)
print("SAMPLE DATA PREVIEW")
print("=" * 80)

if indonesia_success > 0:
    print("\nIndonesia Sample (BCA):")
    sample = [r for r in results['indonesia'] if r['Symbol'] == 'BBCA.JK' and r.get('Status') == 'SUCCESS']
    if sample:
        s = sample[0]
        print(f"  {s['Name']} - Price: {s.get('Current_Price')} {s.get('Currency')}")

if crypto_success > 0:
    print("\nCrypto Sample (Bitcoin):")
    sample = [r for r in results['crypto'] if r['Symbol'] == 'BTC-USD' and r.get('Status') == 'SUCCESS']
    if sample:
        s = sample[0]
        print(f"  {s['Name']} - Price: ${s.get('Current_Price')}")

if us_success > 0:
    print("\nUS Stock Sample (Apple):")
    sample = [r for r in results['us_stocks'] if r['Symbol'] == 'AAPL' and r.get('Status') == 'SUCCESS']
    if sample:
        s = sample[0]
        print(f"  {s['Name']} - Price: ${s.get('Current_Price')}")

print("\n" + "=" * 80)
print("TESTING COMPLETE! All results exported.")
print("=" * 80)
