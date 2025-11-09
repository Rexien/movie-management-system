# mongo_connect.py
from pymongo import MongoClient

def get_client(uri="mongodb://localhost:27017/"):
    """Return a MongoClient. Change URI if using MongoDB Atlas."""
    client = MongoClient(uri)
    return client

def get_db_and_collection(uri="mongodb://localhost:27017/", db_name="entertainment", coll_name="movies"):
    client = get_client(uri)
    db = client[db_name]
    coll = db[coll_name]
    # confirm connection
    client.admin.command('ping')
    print("Connected to MongoDB successfully!")
    return client, db, coll

if __name__ == "__main__":
    get_db_and_collection()
