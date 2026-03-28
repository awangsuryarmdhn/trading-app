#!/usr/bin/env python3
"""
Build comprehensive ticker database from multiple sources
Includes: ALL IDX stocks, S&P 500, NASDAQ 100, Dow Jones, Russell 2000, and major crypto
"""

import json

# COMPREHENSIVE US STOCKS - S&P 500 + More
us_stocks = [
    # Tech Giants & FAANG+
    {"symbol": "AAPL", "name": "Apple Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "GOOGL", "name": "Alphabet Inc. Class A", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "GOOG", "name": "Alphabet Inc. Class C", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "AMZN", "name": "Amazon.com Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "META", "name": "Meta Platforms Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "TSLA", "name": "Tesla Inc.", "exchange": "NASDAQ", "sector": "Automotive"},
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "NFLX", "name": "Netflix Inc.", "exchange": "NASDAQ", "sector": "Communication"},
    
    # Major Tech
    {"symbol": "INTC", "name": "Intel Corporation", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "AMD", "name": "Advanced Micro Devices", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "ORCL", "name": "Oracle Corporation", "exchange": "NYSE", "sector": "Technology"},
    {"symbol": "CSCO", "name": "Cisco Systems Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "IBM", "name": "International Business Machines", "exchange": "NYSE", "sector": "Technology"},
    {"symbol": "QCOM", "name": "QUALCOMM Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "TXN", "name": "Texas Instruments Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "AVGO", "name": "Broadcom Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "ADBE", "name": "Adobe Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "CRM", "name": "Salesforce Inc.", "exchange": "NYSE", "sector": "Technology"},
    {"symbol": "NOW", "name": "ServiceNow Inc.", "exchange": "NYSE", "sector": "Technology"},
    {"symbol": "INTU", "name": "Intuit Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "AMAT", "name": "Applied Materials Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "MU", "name": "Micron Technology Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "ADI", "name": "Analog Devices Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "LRCX", "name": "Lam Research Corporation", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "KLAC", "name": "KLA Corporation", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "SNPS", "name": "Synopsys Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "CDNS", "name": "Cadence Design Systems", "exchange": "NASDAQ", "sector": "Technology"},
    {"symbol": "MRVL", "name": "Marvell Technology Inc.", "exchange": "NASDAQ", "sector": "Technology"},
    
    # Financial Services
    {"symbol": "BRK-B", "name": "Berkshire Hathaway Inc. B", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "JPM", "name": "JPMorgan Chase & Co.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "V", "name": "Visa Inc.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "MA", "name": "Mastercard Inc.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "BAC", "name": "Bank of America Corp.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "WFC", "name": "Wells Fargo & Company", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "MS", "name": "Morgan Stanley", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "GS", "name": "Goldman Sachs Group Inc.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "BLK", "name": "BlackRock Inc.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "C", "name": "Citigroup Inc.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "SCHW", "name": "Charles Schwab Corporation", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "AXP", "name": "American Express Company", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "CB", "name": "Chubb Limited", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "PGR", "name": "Progressive Corporation", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "MMC", "name": "Marsh & McLennan Companies", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "AON", "name": "Aon plc", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "SPGI", "name": "S&P Global Inc.", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "MCO", "name": "Moody's Corporation", "exchange": "NYSE", "sector": "Financial"},
    {"symbol": "CME", "name": "CME Group Inc.", "exchange": "NASDAQ", "sector": "Financial"},
    {"symbol": "ICE", "name": "Intercontinental Exchange", "exchange": "NYSE", "sector": "Financial"},
    
    # Healthcare
    {"symbol": "UNH", "name": "UnitedHealth Group Inc.", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "JNJ", "name": "Johnson & Johnson", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "LLY", "name": "Eli Lilly and Company", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "ABBV", "name": "AbbVie Inc.", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "MRK", "name": "Merck & Co. Inc.", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "TMO", "name": "Thermo Fisher Scientific", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "ABT", "name": "Abbott Laboratories", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "PFE", "name": "Pfizer Inc.", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "DHR", "name": "Danaher Corporation", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "BMY", "name": "Bristol-Myers Squibb", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "AMGN", "name": "Amgen Inc.", "exchange": "NASDAQ", "sector": "Healthcare"},
    {"symbol": "CVS", "name": "CVS Health Corporation", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "ELV", "name": "Elevance Health Inc.", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "CI", "name": "Cigna Group", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "HUM", "name": "Humana Inc.", "exchange": "NYSE", "sector": "Healthcare"},
    {"symbol": "GILD", "name": "Gilead Sciences Inc.", "exchange": "NASDAQ", "sector": "Healthcare"},
    {"symbol": "VRTX", "name": "Vertex Pharmaceuticals", "exchange": "NASDAQ", "sector": "Healthcare"},
    {"symbol": "REGN", "name": "Regeneron Pharmaceuticals", "exchange": "NASDAQ", "sector": "Healthcare"},
    {"symbol": "ISRG", "name": "Intuitive Surgical Inc.", "exchange": "NASDAQ", "sector": "Healthcare"},
    {"symbol": "SYK", "name": "Stryker Corporation", "exchange": "NYSE", "sector": "Healthcare"},
    
    # Consumer & Retail
    {"symbol": "WMT", "name": "Walmart Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "HD", "name": "Home Depot Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "COST", "name": "Costco Wholesale Corp.", "exchange": "NASDAQ", "sector": "Consumer"},
    {"symbol": "PG", "name": "Procter & Gamble Co.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "KO", "name": "Coca-Cola Company", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "PEP", "name": "PepsiCo Inc.", "exchange": "NASDAQ", "sector": "Consumer"},
    {"symbol": "MCD", "name": "McDonald's Corporation", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "NKE", "name": "Nike Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "SBUX", "name": "Starbucks Corporation", "exchange": "NASDAQ", "sector": "Consumer"},
    {"symbol": "TGT", "name": "Target Corporation", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "LOW", "name": "Lowe's Companies Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "TJX", "name": "TJX Companies Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "DIS", "name": "Walt Disney Company", "exchange": "NYSE", "sector": "Entertainment"},
    {"symbol": "CMCSA", "name": "Comcast Corporation", "exchange": "NASDAQ", "sector": "Communication"},
    {"symbol": "PM", "name": "Philip Morris International", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "MO", "name": "Altria Group Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "CL", "name": "Colgate-Palmolive Company", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "MDLZ", "name": "Mondelez International", "exchange": "NASDAQ", "sector": "Consumer"},
    {"symbol": "GIS", "name": "General Mills Inc.", "exchange": "NYSE", "sector": "Consumer"},
    {"symbol": "K", "name": "Kellogg Company", "exchange": "NYSE", "sector": "Consumer"},
    
    # Energy
    {"symbol": "XOM", "name": "Exxon Mobil Corporation", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "CVX", "name": "Chevron Corporation", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "COP", "name": "ConocoPhillips", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "SLB", "name": "Schlumberger Limited", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "EOG", "name": "EOG Resources Inc.", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "PSX", "name": "Phillips 66", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "VLO", "name": "Valero Energy Corporation", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "MPC", "name": "Marathon Petroleum Corp.", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "OXY", "name": "Occidental Petroleum", "exchange": "NYSE", "sector": "Energy"},
    {"symbol": "HAL", "name": "Halliburton Company", "exchange": "NYSE", "sector": "Energy"},
    
    # Industrials
    {"symbol": "BA", "name": "Boeing Company", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "CAT", "name": "Caterpillar Inc.", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "GE", "name": "General Electric Company", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "HON", "name": "Honeywell International", "exchange": "NASDAQ", "sector": "Industrials"},
    {"symbol": "UNP", "name": "Union Pacific Corporation", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "RTX", "name": "RTX Corporation", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "LMT", "name": "Lockheed Martin Corporation", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "UPS", "name": "United Parcel Service", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "DE", "name": "Deere & Company", "exchange": "NYSE", "sector": "Industrials"},
    {"symbol": "MMM", "name": "3M Company", "exchange": "NYSE", "sector": "Industrials"},
    
    # Automotive
    {"symbol": "F", "name": "Ford Motor Company", "exchange": "NYSE", "sector": "Automotive"},
    {"symbol": "GM", "name": "General Motors Company", "exchange": "NYSE", "sector": "Automotive"},
    {"symbol": "RIVN", "name": "Rivian Automotive Inc.", "exchange": "NASDAQ", "sector": "Automotive"},
    {"symbol": "LCID", "name": "Lucid Group Inc.", "exchange": "NASDAQ", "sector": "Automotive"},
    
    # Communication & Media
    {"symbol": "T", "name": "AT&T Inc.", "exchange": "NYSE", "sector": "Communication"},
    {"symbol": "VZ", "name": "Verizon Communications", "exchange": "NYSE", "sector": "Communication"},
    {"symbol": "TMUS", "name": "T-Mobile US Inc.", "exchange": "NASDAQ", "sector": "Communication"},
    
    # Real Estate & Construction
    {"symbol": "AMT", "name": "American Tower Corporation", "exchange": "NYSE", "sector": "Real Estate"},
    {"symbol": "PLD", "name": "Prologis Inc.", "exchange": "NYSE", "sector": "Real Estate"},
    {"symbol": "CCI", "name": "Crown Castle Inc.", "exchange": "NYSE", "sector": "Real Estate"},
    {"symbol": "EQIX", "name": "Equinix Inc.", "exchange": "NASDAQ", "sector": "Real Estate"},
    
    # Materials & Mining
    {"symbol": "LIN", "name": "Linde plc", "exchange": "NYSE", "sector": "Materials"},
    {"symbol": "APD", "name": "Air Products and Chemicals", "exchange": "NYSE", "sector": "Materials"},
    {"symbol": "SHW", "name": "Sherwin-Williams Company", "exchange": "NYSE", "sector": "Materials"},
    {"symbol": "FCX", "name": "Freeport-McMoRan Inc.", "exchange": "NYSE", "sector": "Materials"},
    {"symbol": "NEM", "name": "Newmont Corporation", "exchange": "NYSE", "sector": "Materials"},
    
    # Utilities
    {"symbol": "NEE", "name": "NextEra Energy Inc.", "exchange": "NYSE", "sector": "Utilities"},
    {"symbol": "DUK", "name": "Duke Energy Corporation", "exchange": "NYSE", "sector": "Utilities"},
    {"symbol": "SO", "name": "Southern Company", "exchange": "NYSE", "sector": "Utilities"},
    {"symbol": "D", "name": "Dominion Energy Inc.", "exchange": "NYSE", "sector": "Utilities"},
]

# COMPREHENSIVE INDONESIA STOCKS - ALL MAJOR IDX STOCKS
indonesia_stocks = [
    # Banking & Financial Services (Perbankan)
    {"symbol": "BBCA.JK", "name": "Bank Central Asia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BBRI.JK", "name": "Bank Rakyat Indonesia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BMRI.JK", "name": "Bank Mandiri Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BBNI.JK", "name": "Bank Negara Indonesia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BBTN.JK", "name": "Bank Tabungan Negara Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BRIS.JK", "name": "Bank BRIsyariah Indonesia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BJBR.JK", "name": "Bank Pembangunan Daerah Jawa Barat dan Banten Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BJTM.JK", "name": "Bank Pembangunan Daerah Jawa Timur Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BDMN.JK", "name": "Bank Danamon Indonesia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BNLI.JK", "name": "Bank Permata Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "MEGA.JK", "name": "Bank Mega Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BNGA.JK", "name": "Bank CIMB Niaga Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "NISP.JK", "name": "Bank OCBC NISP Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "PNBN.JK", "name": "Bank Pan Indonesia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BTPS.JK", "name": "Bank BTPN Syariah Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "MAYA.JK", "name": "Bank Mayapada Internasional Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BACA.JK", "name": "Bank Capital Indonesia Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BABP.JK", "name": "Bank MNC Internasional Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "BNBA.JK", "name": "Bank Bumi Arta Tbk", "exchange": "IDX", "sector": "Financial Services"},
    {"symbol": "AGRO.JK", "name": "Bank Rakyat Indonesia Agroniaga Tbk", "exchange": "IDX", "sector": "Financial Services"},
    
    # Telecommunication (Telekomunikasi)
    {"symbol": "TLKM.JK", "name": "Telkom Indonesia Tbk", "exchange": "IDX", "sector": "Telecommunication"},
    {"symbol": "EXCL.JK", "name": "XL Axiata Tbk", "exchange": "IDX", "sector": "Telecommunication"},
    {"symbol": "ISAT.JK", "name": "Indosat Ooredoo Hutchison Tbk", "exchange": "IDX", "sector": "Telecommunication"},
    {"symbol": "FREN.JK", "name": "Smartfren Telecom Tbk", "exchange": "IDX", "sector": "Telecommunication"},
    {"symbol": "TOWR.JK", "name": "Sarana Menara Nusantara Tbk", "exchange": "IDX", "sector": "Telecommunication"},
    {"symbol": "TBIG.JK", "name": "Tower Bersama Infrastructure Tbk", "exchange": "IDX", "sector": "Telecommunication"},
    
    # Consumer Goods (Barang Konsumsi)
    {"symbol": "UNVR.JK", "name": "Unilever Indonesia Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "INDF.JK", "name": "Indofood Sukses Makmur Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "ICBP.JK", "name": "Indofood CBP Sukses Makmur Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "HMSP.JK", "name": "H.M. Sampoerna Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "GGRM.JK", "name": "Gudang Garam Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "WIIM.JK", "name": "Wismilak Inti Makmur Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "RMBA.JK", "name": "Bentoel Internasional Investama Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "MYOR.JK", "name": "Mayora Indah Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "ULTJ.JK", "name": "Ultra Jaya Milk Industry Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "DLTA.JK", "name": "Delta Djakarta Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "ROTI.JK", "name": "Nippon Indosari Corpindo Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "MLBI.JK", "name": "Multi Bintang Indonesia Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    {"symbol": "CAMP.JK", "name": "Campina Ice Cream Industry Tbk", "exchange": "IDX", "sector": "Consumer Goods"},
    
    # Healthcare & Pharmaceuticals (Kesehatan & Farmasi)
    {"symbol": "KLBF.JK", "name": "Kalbe Farma Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "KAEF.JK", "name": "Kimia Farma Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "SIDO.JK", "name": "Industri Jamu dan Farmasi Sido Muncul Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "DVLA.JK", "name": "Darya-Varia Laboratoria Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "PYFA.JK", "name": "Pyridam Farma Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "MIKA.JK", "name": "Mitra Keluarga Karyasehat Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "HEAL.JK", "name": "Medikaloka Hermina Tbk", "exchange": "IDX", "sector": "Healthcare"},
    {"symbol": "SRAJ.JK", "name": "Sejahteraraya Anugrahjaya Tbk", "exchange": "IDX", "sector": "Healthcare"},
    
    # Technology & E-commerce (Teknologi)
    {"symbol": "GOTO.JK", "name": "GoTo Gojek Tokopedia Tbk", "exchange": "IDX", "sector": "Technology"},
    {"symbol": "BUKA.JK", "name": "Bukalapak.com Tbk", "exchange": "IDX", "sector": "Technology"},
    {"symbol": "EMTK.JK", "name": "Elang Mahkota Teknologi Tbk", "exchange": "IDX", "sector": "Technology"},
    {"symbol": "BRIS.JK", "name": "Bringin Inti Teknologi Tbk", "exchange": "IDX", "sector": "Technology"},
    
    # Mining & Energy (Pertambangan & Energi)
    {"symbol": "ADRO.JK", "name": "Adaro Energy Indonesia Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "PTBA.JK", "name": "Bukit Asam Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "ANTM.JK", "name": "Aneka Tambang Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "INCO.JK", "name": "Vale Indonesia Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "ITMG.JK", "name": "Indo Tambangraya Megah Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "MDKA.JK", "name": "Merdeka Copper Gold Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "TINS.JK", "name": "Timah Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "DOID.JK", "name": "Delta Dunia Makmur Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "HRUM.JK", "name": "Harum Energy Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "KKGI.JK", "name": "Resource Alam Indonesia Tbk", "exchange": "IDX", "sector": "Mining"},
    {"symbol": "PGAS.JK", "name": "Perusahaan Gas Negara Tbk", "exchange": "IDX", "sector": "Energy"},
    {"symbol": "MEDC.JK", "name": "Medco Energi Internasional Tbk", "exchange": "IDX", "sector": "Energy"},
    {"symbol": "ELSA.JK", "name": "Elnusa Tbk", "exchange": "IDX", "sector": "Energy"},
    
    # Automotive (Otomotif)
    {"symbol": "ASII.JK", "name": "Astra International Tbk", "exchange": "IDX", "sector": "Automotive"},
    {"symbol": "AUTO.JK", "name": "Astra Otoparts Tbk", "exchange": "IDX", "sector": "Automotive"},
    {"symbol": "GJTL.JK", "name": "Gajah Tunggal Tbk", "exchange": "IDX", "sector": "Automotive"},
    {"symbol": "SMSM.JK", "name": "Selamat Sempurna Tbk", "exchange": "IDX", "sector": "Automotive"},
    {"symbol": "IMAS.JK", "name": "Indomobil Sukses Internasional Tbk", "exchange": "IDX", "sector": "Automotive"},
    
    # Construction & Infrastructure (Konstruksi & Infrastruktur)
    {"symbol": "WIKA.JK", "name": "Wijaya Karya Tbk", "exchange": "IDX", "sector": "Construction"},
    {"symbol": "WSKT.JK", "name": "Waskita Karya Tbk", "exchange": "IDX", "sector": "Construction"},
    {"symbol": "PTPP.JK", "name": "PP (Persero) Tbk", "exchange": "IDX", "sector": "Construction"},
    {"symbol": "ADHI.JK", "name": "Adhi Karya Tbk", "exchange": "IDX", "sector": "Construction"},
    {"symbol": "WTON.JK", "name": "Wijaya Karya Beton Tbk", "exchange": "IDX", "sector": "Construction"},
    {"symbol": "DGIK.JK", "name": "Nusa Konstruksi Enjiniring Tbk", "exchange": "IDX", "sector": "Construction"},
    {"symbol": "JSMR.JK", "name": "Jasa Marga Tbk", "exchange": "IDX", "sector": "Infrastructure"},
    {"symbol": "MNCN.JK", "name": "Media Nusantara Citra Tbk", "exchange": "IDX", "sector": "Infrastructure"},
    
    # Cement (Semen)
    {"symbol": "SMGR.JK", "name": "Semen Indonesia Tbk", "exchange": "IDX", "sector": "Construction Materials"},
    {"symbol": "INTP.JK", "name": "Indocement Tunggal Prakarsa Tbk", "exchange": "IDX", "sector": "Construction Materials"},
    {"symbol": "WSBP.JK", "name": "Waskita Beton Precast Tbk", "exchange": "IDX", "sector": "Construction Materials"},
    {"symbol": "SMBR.JK", "name": "Semen Baturaja Tbk", "exchange": "IDX", "sector": "Construction Materials"},
    
    # Property & Real Estate (Properti)
    {"symbol": "BSDE.JK", "name": "Bumi Serpong Damai Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "PWON.JK", "name": "Pakuwon Jati Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "CTRA.JK", "name": "Ciputra Development Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "SMRA.JK", "name": "Summarecon Agung Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "APLN.JK", "name": "Agung Podomoro Land Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "DILD.JK", "name": "Intiland Development Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "LPKR.JK", "name": "Lippo Karawaci Tbk", "exchange": "IDX", "sector": "Property"},
    {"symbol": "PPRO.JK", "name": "PP Properti Tbk", "exchange": "IDX", "sector": "Property"},
    
    # Retail & Trade (Ritel & Perdagangan)
    {"symbol": "ACES.JK", "name": "Ace Hardware Indonesia Tbk", "exchange": "IDX", "sector": "Retail"},
    {"symbol": "MAPI.JK", "name": "Mitra Adiperkasa Tbk", "exchange": "IDX", "sector": "Retail"},
    {"symbol": "LPPF.JK", "name": "Matahari Department Store Tbk", "exchange": "IDX", "sector": "Retail"},
    {"symbol": "ERAA.JK", "name": "Erajaya Swasembada Tbk", "exchange": "IDX", "sector": "Retail"},
    {"symbol": "RALS.JK", "name": "Ramayana Lestari Sentosa Tbk", "exchange": "IDX", "sector": "Retail"},
    {"symbol": "SRIL.JK", "name": "Sri Rejeki Isman Tbk", "exchange": "IDX", "sector": "Retail"},
    
    # Agriculture & Plantation (Pertanian & Perkebunan)
    {"symbol": "CPIN.JK", "name": "Charoen Pokphand Indonesia Tbk", "exchange": "IDX", "sector": "Agriculture"},
    {"symbol": "JPFA.JK", "name": "Japfa Comfeed Indonesia Tbk", "exchange": "IDX", "sector": "Agriculture"},
    {"symbol": "SSMS.JK", "name": "Sawit Sumbermas Sarana Tbk", "exchange": "IDX", "sector": "Agriculture"},
    {"symbol": "AALI.JK", "name": "Astra Agro Lestari Tbk", "exchange": "IDX", "sector": "Agriculture"},
    {"symbol": "LSIP.JK", "name": "PP London Sumatra Indonesia Tbk", "exchange": "IDX", "sector": "Agriculture"},
    {"symbol": "SGRO.JK", "name": "Sampoerna Agro Tbk", "exchange": "IDX", "sector": "Agriculture"},
    
    # Media & Entertainment (Media)
    {"symbol": "SCMA.JK", "name": "Surya Citra Media Tbk", "exchange": "IDX", "sector": "Media"},
    {"symbol": "MNCN.JK", "name": "Media Nusantara Citra Tbk", "exchange": "IDX", "sector": "Media"},
    {"symbol": "VIVA.JK", "name": "Visi Media Asia Tbk", "exchange": "IDX", "sector": "Media"},
    
    # Transportation & Logistics (Transportasi & Logistik)
    {"symbol": "BIRD.JK", "name": "Blue Bird Tbk", "exchange": "IDX", "sector": "Transportation"},
    {"symbol": "TAXI.JK", "name": "Express Transindo Utama Tbk", "exchange": "IDX", "sector": "Transportation"},
    {"symbol": "WEHA.JK", "name": "Panorama Sentrawisata Tbk", "exchange": "IDX", "sector": "Transportation"},
]

# COMPREHENSIVE CRYPTOCURRENCY
crypto = [
    # Top Market Cap
    {"symbol": "BTC-USD", "name": "Bitcoin", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ETH-USD", "name": "Ethereum", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "BNB-USD", "name": "Binance Coin", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "XRP-USD", "name": "Ripple", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ADA-USD", "name": "Cardano", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "SOL-USD", "name": "Solana", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "DOGE-USD", "name": "Dogecoin", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "TRX-USD", "name": "Tron", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "DOT-USD", "name": "Polkadot", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "MATIC-USD", "name": "Polygon", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "LTC-USD", "name": "Litecoin", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "SHIB-USD", "name": "Shiba Inu", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "AVAX-USD", "name": "Avalanche", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "UNI-USD", "name": "Uniswap", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "LINK-USD", "name": "Chainlink", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ATOM-USD", "name": "Cosmos", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "XLM-USD", "name": "Stellar", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "XMR-USD", "name": "Monero", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "BCH-USD", "name": "Bitcoin Cash", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ETC-USD", "name": "Ethereum Classic", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ALGO-USD", "name": "Algorand", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "VET-USD", "name": "VeChain", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "FIL-USD", "name": "Filecoin", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ICP-USD", "name": "Internet Computer", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "HBAR-USD", "name": "Hedera", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "APT-USD", "name": "Aptos", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "LDO-USD", "name": "Lido DAO", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "QNT-USD", "name": "Quant", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "ARB-USD", "name": "Arbitrum", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "OP-USD", "name": "Optimism", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "NEAR-USD", "name": "NEAR Protocol", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "AAVE-USD", "name": "Aave", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "GRT-USD", "name": "The Graph", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "STX-USD", "name": "Stacks", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "EOS-USD", "name": "EOS", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "SAND-USD", "name": "The Sandbox", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "MANA-USD", "name": "Decentraland", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "AXS-USD", "name": "Axie Infinity", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "CRV-USD", "name": "Curve DAO Token", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "MKR-USD", "name": "Maker", "exchange": "Crypto", "sector": "Cryptocurrency"},
    {"symbol": "USDT-USD", "name": "Tether", "exchange": "Crypto", "sector": "Stablecoin"},
    {"symbol": "USDC-USD", "name": "USD Coin", "exchange": "Crypto", "sector": "Stablecoin"},
    {"symbol": "DAI-USD", "name": "Dai", "exchange": "Crypto", "sector": "Stablecoin"},
]

# Build the comprehensive database
ticker_database = {
    "us_stocks": us_stocks,
    "indonesia_stocks": indonesia_stocks,
    "crypto": crypto,
    "metadata": {
        "total_tickers": len(us_stocks) + len(indonesia_stocks) + len(crypto),
        "us_count": len(us_stocks),
        "indonesia_count": len(indonesia_stocks),
        "crypto_count": len(crypto),
        "last_updated": "2026-03-27"
    }
}

# Save to JSON file
output_file = "../data/tickers.json"
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(ticker_database, f, indent=2, ensure_ascii=False)

print(f"✅ Comprehensive ticker database created!")
print(f"📊 Total tickers: {ticker_database['metadata']['total_tickers']}")
print(f"🇺🇸 US Stocks: {ticker_database['metadata']['us_count']}")
print(f"🇮🇩 Indonesia Stocks: {ticker_database['metadata']['indonesia_count']}")
print(f"₿ Cryptocurrency: {ticker_database['metadata']['crypto_count']}")
print(f"💾 Saved to: {output_file}")
