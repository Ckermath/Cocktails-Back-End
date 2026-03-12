from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017")
db = client.Cocktail_DB
users = db.users

# Delete all documents in the users collection
result = users.delete_many({})

print(f"Deleted {result.deleted_count} documents from the users collection.")
