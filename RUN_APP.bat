@echo off
REM ═══════════════════════════════════════════════════════════════════════════
REM 📊 BACKTESTING TRADING STRATEGY PRO - LAUNCHER
REM ═══════════════════════════════════════════════════════════════════════════
REM
REM Script untuk menjalankan aplikasi Backtesting Trading Strategy Pro
REM dengan MongoDB Cloud Database
REM
REM USAGE:
REM   Double-click file ini atau jalankan dari command prompt
REM
REM REQUIREMENTS:
REM   - Python 3.11 atau 3.12 (RECOMMENDED, tidak 3.14)
REM   - pip packages: streamlit, yfinance, pandas, plotly, pymongo, python-dotenv
REM   - MongoDB Atlas connection (lihat .env file)
REM
REM AUTHOR: 0x0 Trading Team
REM VERSION: 2.0.0
REM ═══════════════════════════════════════════════════════════════════════════

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  📊 BACKTESTING TRADING STRATEGY PRO - LAUNCHER              ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python tidak ditemukan!
    echo.
    echo 💡 Silakan install Python 3.12 dari:
    echo    https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

REM Show Python version
echo 🐍 Python version:
python --version
echo.

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  WARNING: File .env tidak ditemukan!
    echo.
    echo 💡 Silakan buat file .env dengan konfigurasi MongoDB:
    echo    MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
    echo    MONGODB_DATABASE=trading_app
    echo.
    echo 📖 Lihat docs/MONGODB_SETUP_ID.md untuk panduan lengkap
    echo.
    pause
    exit /b 1
)

REM Check if requirements are installed
echo 📦 Checking dependencies...
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ ERROR: Gagal install dependencies!
        pause
        exit /b 1
    )
)

echo ✅ Dependencies OK
echo.

REM Launch Streamlit app
echo 🚀 Starting Backtesting Trading Strategy Pro...
echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  🌐 Aplikasi akan terbuka di browser Anda                    ║
echo ║  📍 URL: http://localhost:8501                               ║
echo ║                                                              ║
echo ║  ⏹️  Tekan Ctrl+C untuk menghentikan server                  ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

streamlit run streamlit\app.py --server.port 8501 --server.headless false

REM If streamlit exits
echo.
echo 👋 Aplikasi telah dihentikan
pause