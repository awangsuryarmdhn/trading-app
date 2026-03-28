#!/usr/bin/env python3
"""
Upload Ticker Data to MongoDB Atlas
Reads tickers.json and uploads to MongoDB cloud database
"""

import json
import os
from pathlib import Path
from pymongo import MongoClient, ASCENDING, TEXT
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

def upload_tickers_to_mongodb():
    """Upload ticker data from JSON to MongoDB"""
    
    print("🚀 Starting MongoDB upload process...")
    
    # Get MongoDB connection string from environment
    mongodb_uri = os.getenv('MONGODB_URI')
    mongodb_database = os.getenv('MONGODB_DATABASE', 'trading_app')
    
    if not mongodb_uri:
        print("❌ ERROR: MONGODB_URI not found in .env file!")
        print("Please create .env file with your MongoDB connection string.")
        print("See .env.example for template.")
        return False
    
    if '<username>' in mongodb_uri or '<password>' in mongodb_uri:
        print("❌ ERROR: Please replace <username> and <password> in .env file!")
        return False
    
    try:
        # Connect to MongoDB
        print("\n📡 Connecting to MongoDB Atlas...")
        client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
        
        # Test connection
        client.admin.command('ping')
        print("✅ Connected to MongoDB Atlas successfully!")
        
        # Get database and collection
        db = client[mongodb_database]
        tickers_collection = db['tickers']
        metadata_collection = db['metadata']
        
        # Load ticker data from JSON
        json_path = Path(__file__).parent.parent / "data" / "tickers.json"
        print(f"\n📂 Loading data from: {json_path}")
        
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Prepare documents for MongoDB
        all_tickers = []
        
        # US Stocks
        for ticker in data['us_stocks']:
            ticker['market'] = 'US'
            all_tickers.append(ticker)
        
        # Indonesia Stocks
        for ticker in data['indonesia_stocks']:
            ticker['market'] = 'Indonesia'
            all_tickers.append(ticker)
        
        # Crypto
        for ticker in data['crypto']:
            ticker['market'] = 'Crypto'
            all_tickers.append(ticker)
        
        print(f"📊 Total tickers to upload: {len(all_tickers)}")
        
        # Clear existing data (optional - comment out to keep existing)
        print("\n🗑️  Clearing existing ticker data...")
        tickers_collection.delete_many({})
        
        # Insert all tickers
        print("📤 Uploading tickers to MongoDB...")
        result = tickers_collection.insert_many(all_tickers)
        print(f"✅ Uploaded {len(result.inserted_ids)} tickers successfully!")
        
        # Create indexes for fast searching
        print("\n🔍 Creating search indexes...")
        tickers_collection.create_index([("symbol", ASCENDING)])
        tickers_collection.create_index([("name", TEXT)])
        tickers_collection.create_index([("market", ASCENDING)])
        tickers_collection.create_index([("sector", ASCENDING)])
        print("✅ Indexes created!")
        
        # Save metadata
        print("\n💾 Saving metadata...")
        metadata = {
            "total_tickers": len(all_tickers),
            "us_count": len(data['us_stocks']),
            "indonesia_count": len(data['indonesia_stocks']),
            "crypto_count": len(data['crypto']),
            "last_updated": datetime.now().isoformat(),
            "source": "tickers.json"
        }
        metadata_collection.delete_many({})
        metadata_collection.insert_one(metadata)
        print("✅ Metadata saved!")
        
        # Display summary
        print("\n" + "="*60)
        print("🎉 UPLOAD COMPLETE!")
        print("="*60)
        print(f"📊 Total Tickers: {len(all_tickers)}")
        print(f"🇺🇸 US Stocks: {len(data['us_stocks'])}")
        print(f"🇮🇩 Indonesia Stocks: {len(data['indonesia_stocks'])}")
        print(f"₿ Cryptocurrency: {len(data['crypto'])}")
        print(f"🗄️  Database: {mongodb_database}")
        print(f"📚 Collection: tickers")
        print("="*60)
        
        # Test query
        print("\n🧪 Testing query (first 5 tickers):")
        for ticker in tickers_collection.find().limit(5):
            print(f"  - {ticker['symbol']}: {ticker['name']} ({ticker['market']})")
        
        # Close connection
        client.close()
        print("\n✅ MongoDB connection closed.")
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Check your .env file has correct MONGODB_URI")
        print("2. Check Network Access in MongoDB Atlas (allow 0.0.0.0/0)")
        print("3. Check Database User credentials")
        print("4. Run: pip install pymongo dnspython python-dotenv")
        return False

if __name__ == "__main__":
    success = upload_tickers_to_mongodb()
    if success:
        print("\n🎯 Next step: Run the Streamlit app!")
        print("   python -m streamlit run streamlit/backtest_app_mongodb.py")
    else:
        print("\n⚠️  Please fix the errors above and try again.")
