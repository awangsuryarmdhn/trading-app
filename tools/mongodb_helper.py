#!/usr/bin/env python3
"""
MongoDB Database Helper
Utility functions for ticker database operations
"""

import os
from pymongo import MongoClient, ASCENDING, TEXT
from dotenv import load_dotenv
from typing import List, Dict, Optional

# Load environment variables
load_dotenv()

class TickerDatabase:
    """MongoDB helper class for ticker operations"""
    
    def __init__(self):
        """Initialize MongoDB connection"""
        self.mongodb_uri = os.getenv('MONGODB_URI')
        self.mongodb_database = os.getenv('MONGODB_DATABASE', 'trading_app')
        self.client = None
        self.db = None
        self.tickers = None
        
    def connect(self):
        """Connect to MongoDB"""
        if not self.mongodb_uri:
            raise ValueError("MONGODB_URI not found in environment variables")
        
        self.client = MongoClient(self.mongodb_uri, serverSelectionTimeoutMS=5000)
        self.db = self.client[self.mongodb_database]
        self.tickers = self.db['tickers']
        
        # Test connection
        self.client.admin.command('ping')
        return True
    
    def disconnect(self):
        """Close MongoDB connection"""
        if self.client:
            self.client.close()
    
    def search_tickers(self, query: str, market: Optional[str] = None, limit: int = 50) -> List[Dict]:
        """
        Search tickers by symbol or name
        
        Args:
            query: Search term (symbol or name)
            market: Filter by market ('US', 'Indonesia', 'Crypto', or None for all)
            limit: Maximum results to return
        
        Returns:
            List of ticker documents
        """
        if not query:
            # Return all if no query
            filter_query = {}
        else:
            # Case-insensitive search in symbol or name
            filter_query = {
                "$or": [
                    {"symbol": {"$regex": query, "$options": "i"}},
                    {"name": {"$regex": query, "$options": "i"}}
                ]
            }
        
        # Add market filter if specified
        if market:
            filter_query["market"] = market
        
        results = list(self.tickers.find(filter_query).limit(limit))
        return results
    
    def get_ticker_by_symbol(self, symbol: str) -> Optional[Dict]:
        """Get ticker by exact symbol match"""
        return self.tickers.find_one({"symbol": symbol.upper()})
    
    def get_all_tickers(self, market: Optional[str] = None) -> List[Dict]:
        """Get all tickers, optionally filtered by market"""
        filter_query = {"market": market} if market else {}
        return list(self.tickers.find(filter_query))
    
    def count_tickers(self, market: Optional[str] = None) -> int:
        """Count tickers, optionally filtered by market"""
        filter_query = {"market": market} if market else {}
        return self.tickers.count_documents(filter_query)
    
    def get_markets(self) -> List[str]:
        """Get list of unique markets"""
        return self.tickers.distinct("market")
    
    def get_sectors(self, market: Optional[str] = None) -> List[str]:
        """Get list of unique sectors"""
        filter_query = {"market": market} if market else {}
        return self.tickers.distinct("sector", filter_query)

# Example usage
if __name__ == "__main__":
    # Test the database helper
    db = TickerDatabase()
    
    try:
        print("Connecting to MongoDB...")
        db.connect()
        print("✅ Connected!")
        
        print(f"\nTotal tickers: {db.count_tickers()}")
        print(f"US tickers: {db.count_tickers('US')}")
        print(f"Indonesia tickers: {db.count_tickers('Indonesia')}")
        print(f"Crypto tickers: {db.count_tickers('Crypto')}")
        
        print("\nSearching for 'Bank'...")
        results = db.search_tickers("Bank", market="Indonesia", limit=5)
        for r in results:
            print(f"  - {r['symbol']}: {r['name']}")
        
        print("\nSearching for 'Apple'...")
        results = db.search_tickers("Apple", market="US")
        for r in results:
            print(f"  - {r['symbol']}: {r['name']}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        db.disconnect()
        print("\n✅ Disconnected")
