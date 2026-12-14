from pymongo import MongoClient

PROTOCOL = "mongodb"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = "localhost"
PORT = 27017

client = MongoClient(f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}")
db = client["database"]

def create_collection(name: str):
    collections = db.list_collection_names()
    if name not in collections:
        db.create_collection(name)

if __name__ == "__main__":
    create_collection("user")
    print(db.list_collection_names())