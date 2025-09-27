# db/session.py
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
# Database name
DB_NAME = os.getenv("MONGO_DB", "cricket")

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

# Collections
players_collection = db["players"]
teams_collection = db["teams"]
matches_collection = db["matches"]
player_match_stats_collection = db["player_match_stats"]
