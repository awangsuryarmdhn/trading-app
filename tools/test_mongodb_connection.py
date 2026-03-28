#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test MongoDB Connection
Simple script to verify MongoDB Atlas connection works
"""

import os
import sys
import ssl
from pymongo import MongoClient
from dotenv import load_dotenv

# Fix Windows console encoding for emoji support
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

def test_mongodb_connection():
    """Test MongoDB connection and display info"""
    
    print("🧪 Testing MongoDB Connection...")
    print("="*60)
    
    # Get connection string
    mongodb_uri = os.getenv('MONGODB_URI')
    mongodb_database = os.getenv('MONGODB_DATABASE', 'trading_app')
    
    if not mongodb_uri:
        print("❌ ERROR: MONGODB_URI not found in .env file!")
        return False
    
    if '<username>' in mongodb_uri or '<password>' in mongodb_uri:
        print("❌ ERROR: Please replace <username> and <password> in .env file!")
        return False
    
    try:
        # Connect with SSL/TLS configuration for Python 3.14+
        print("\n📡 Connecting to MongoDB Atlas...")
        
        # Try with tlsAllowInvalidCertificates for Python 3.14 compatibility
        try:
            client = MongoClient(
                mongodb_uri, 
                serverSelectionTimeoutMS=5000,
                tlsAllowInvalidCertificates=True
            )
            client.admin.command('ping')
            print("✅ Connection successful! (using TLS compatibility mode)")
        except Exception as ssl_error:
            # Fallback: try with tlsInsecure
            print("⚠️  Trying alternative SSL configuration...")
            client = MongoClient(
                mongodb_uri, 
                serverSelectionTimeoutMS=5000,
                tlsInsecure=True
            )
            client.admin.command('ping')
            print("✅ Connection successful! (using TLS insecure mode)")
        
        # Get database
        db = client[mongodb_database]
        
        # List collections
        print(f"\n📚 Database: {mongodb_database}")
        collections = db.list_collection_names()
        print(f"📂 Collections: {collections}")
        
        # Get ticker count
        if 'tickers' in collections:
            tickers_collection = db['tickers']
            count = tickers_collection.count_documents({})
            print(f"\n📊 Total tickers in database: {count}")
            
            # Show sample
            if count > 0:
                print("\n🔍 Sample tickers:")
                for ticker in tickers_collection.find().limit(5):
                    print(f"  - {ticker['symbol']}: {ticker['name']} ({ticker['market']})")
                
                # Count by market
                print("\n📈 Breakdown by market:")
                for market in ['US', 'Indonesia', 'Crypto']:
                    market_count = tickers_collection.count_documents({'market': market})
                    print(f"  - {market}: {market_count} tickers")
        else:
            print("\n⚠️  'tickers' collection not found!")
            print("   Run: python tools/upload_tickers_to_mongodb.py")
        
        # Close connection
        client.close()
        print("\n✅ Test completed successfully!")
        print("="*60)
        return True
        
    except Exception as e:
        print(f"\n❌ Connection failed: {str(e)}")
        print("\n🔧 Troubleshooting:")
        print("1. Check .env file exists with MONGODB_URI")
        print("2. Check Network Access in MongoDB Atlas")
        print("3. Check Database User credentials")
        print("4. Install: pip install pymongo dnspython python-dotenv")
        print("="*60)
        return False

if __name__ == "__main__":
    test_mongodb_connection()
