# db/curd.py
from db.session import players_collection
from bson.objectid import ObjectId
from typing import Optional, Dict, Any

def upsert_player(player: Dict[str, Any]) -> Dict[str, Any]:
    """
    Upsert player using provider + provider_id as unique key.
    Returns the upserted document (with _id).
    """
    query = {"provider": player["provider"], "provider_id": player["provider_id"]}
    # Remove id if present to avoid conflicts
    player_to_set = {k: v for k, v in player.items() if k not in ("_id", "id")}
    result = players_collection.update_one(query, {"$set": player_to_set}, upsert=True)
    # fetch document
    doc = players_collection.find_one(query)
    # Convert ObjectId to string for convenience
    if doc and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

def get_player(provider: str, provider_id: str) -> Optional[Dict[str, Any]]:
    doc = players_collection.find_one({"provider": provider, "provider_id": provider_id})
    if doc and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

def insert_player(player: Dict[str, Any]) -> Dict[str, Any]:
    """
    Insert new player and return inserted doc
    """
    res = players_collection.insert_one(player)
    doc = players_collection.find_one({"_id": res.inserted_id})
    if doc and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc
