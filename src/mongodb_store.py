# mongodb_store.py
# Simple MongoDB helper to save interactions. Fill MONGODB_URI in config.py before use.

from pymongo import MongoClient
from .config import MONGODB_URI, MONGODB_DB

def get_db():
    if "<username>" in MONGODB_URI:
        raise ValueError("Please update MONGODB_URI in src/config.py with your actual MongoDB Atlas credentials.")
    client = MongoClient(MONGODB_URI)
    return client[MONGODB_DB]

def save_interaction(collection_name, payload):
    db = get_db()
    col = db[collection_name]
    res = col.insert_one(payload)
    return res.inserted_id
