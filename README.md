# 📊 Backtesting Trading Strategy Pro

Professional backtesting platform dengan MongoDB Cloud Database untuk menganalisis strategi trading di berbagai market.

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12-green)
![License](https://img.shields.io/badge/license-MIT-yellow)

---

## ✨ Features

### 🎯 Core Features
- **☁️ Cloud Database**: MongoDB Atlas dengan 279+ tickers
- **🔍 Smart Search**: Real-time search & autocomplete
- **📊 Multiple Strategies**: Moving Average Crossover, RSI Strategy
- **📈 Interactive Charts**: Visualisasi dengan Plotly
- **📉 Risk Analytics**: Sharpe ratio, maximum drawdown, win rate
- **💾 Export Data**: CSV & detailed reports

### 🌍 Supported Markets
- 🇮🇩 **Indonesia Stock Exchange (IDX)** - Saham Indonesia
- 🇺🇸 **US Stock Market** - NYSE & NASDAQ
- ₿ **Cryptocurrency** - Bitcoin, Ethereum, dll.

---

## 🚀 Quick Start

### Prerequisites

1. **Python 3.11 atau 3.12** (RECOMMENDED)
   - ⚠️ **JANGAN gunakan Python 3.14** (ada SSL/TLS compatibility issue)
   - Download: https://www.python.org/downloads/

2. **MongoDB Atlas Account**
   - Gratis untuk development
   - Daftar: https://www.mongodb.com/cloud/atlas

### Installation

1. **Clone atau download project ini**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure MongoDB**
   - Copy `.env.example` ke `.env`
   - Edit `.env` dengan MongoDB URI Anda:
   ```
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
   MONGODB_DATABASE=trading_app
   ```

4. **Run the application**
   ```bash
   # Windows - Double click
   RUN_APP.bat
   
   # Atau dari command line
   streamlit run streamlit\app.py
   ```

5. **Open browser**
   - URL: http://localhost:8501

---

## 📁 Project Structure

```
0x0/
├── streamlit/
│   └── app.py                 # Main Streamlit application
├── tools/
│   ├── mongodb_helper.py      # MongoDB connection helper
│   ├── test_mongodb_connection.py  # Database connection test
│   ├── upload_tickers_to_mongodb.py  # Upload tickers to DB
│   └── build_comprehensive_tickers.py  # Build ticker list
├── data/
│   └── tickers.json           # Ticker data
├── docs/
│   ├── MONGODB_SETUP_ID.md    # MongoDB setup guide (Indonesian)
│   ├── MONGODB_CONNECTION_ISSUE.md  # SSL/TLS troubleshooting
│   └── QUICK_START_WEB_APP.md # Quick start guide
├── .env                       # Environment config (private)
├── .env.example               # Environment template
├── requirements.txt           # Python dependencies
├── RUN_APP.bat                # Windows launcher
└── README.md                  # This file
```

---

## 🎯 Trading Strategies

### 1. Moving Average Crossover

**Logic:**
- **BUY** when Fast MA crosses above Slow MA
- **SELL** when Fast MA crosses below Slow MA

**Parameters:**
- Fast MA Period: 5-50 (default: 10)
- Slow MA Period: 20-200 (default: 50)

**Best for:** Trending markets

### 2. RSI Strategy

**Logic:**
- **BUY** when RSI < oversold level (e.g., 30)
- **SELL** when RSI > overbought level (e.g., 70)

**Parameters:**
- RSI Period: 7-30 (default: 14)
- Oversold Level: 20-40 (default: 30)
- Overbought Level: 60-80 (default: 70)

**Best for:** Range-bound markets

---

## 📊 Performance Metrics

Aplikasi menghitung metrik berikut:

| Metric | Description |
|--------|-------------|
| **Strategy Return** | Total return dari strategi |
| **Buy & Hold Return** | Return jika beli dan tahan |
| **Outperformance** | Selisih strategy vs buy & hold |
| **Win Rate** | Persentase trade yang profit |
| **Sharpe Ratio** | Risk-adjusted return |
| **Max Drawdown** | Penurunan maksimum dari puncak |
| **Profit Factor** | Rasio profit vs loss |

---

## 🔧 Troubleshooting

### Python 3.14 SSL/TLS Error

Jika menggunakan Python 3.14, Anda akan mendapat error:
```
SSL handshake failed: [SSL: TLSV1_ALERT_INTERNAL_ERROR]
```

**Solusi:**
1. Downgrade ke Python 3.12 (RECOMMENDED)
2. Lihat `docs/MONGODB_CONNECTION_ISSUE.md` untuk alternatif lain

### MongoDB Connection Failed

**Checklist:**
- [ ] File `.env` ada dengan `MONGODB_URI` yang benar
- [ ] Network Access di MongoDB Atlas sudah allow `0.0.0.0/0`
- [ ] Username dan password database benar
- [ ] Tidak ada typo di connection string

### No Data Available

Jika ticker tidak memiliki data:
- Pastikan ticker symbol benar
- Cek apakah market sedang buka
- Coba periode tanggal yang berbeda

---

## 📖 Documentation

- [MongoDB Setup Guide (Indonesian)](docs/MONGODB_SETUP_ID.md)
- [Quick Start Guide](docs/QUICK_START_WEB_APP.md)
- [SSL/TLS Troubleshooting](docs/MONGODB_CONNECTION_ISSUE.md)

---

## 🛠️ Development

### Adding New Strategies

1. Buka `streamlit/app.py`
2. Tambahkan fungsi strategy baru:
```python
def calculate_your_strategy(df, param1, param2, commission):
    # Your strategy logic here
    return df
```
3. Tambahkan ke sidebar selectbox
4. Update chart visualization

### Adding New Tickers

```bash
python tools/upload_tickers_to_mongodb.py
```

---

## 📝 License

MIT License - Feel free to use and modify.

---

## 👨‍💻 Author

**0x0 Trading Team**

---

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) - Web framework
- [Plotly](https://plotly.com/) - Interactive charts
- [yfinance](https://pypi.org/project/yfinance/) - Yahoo Finance data
- [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) - Cloud database

---

## 📞 Support

Jika ada pertanyaan atau masalah:
1. Cek dokumentasi di folder `docs/`
2. Lihat troubleshooting section di atas
3. Test koneksi database: `python tools/test_mongodb_connection.py`

---

**Happy Backtesting! 📈💰**