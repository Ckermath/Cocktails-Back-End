from pymongo import MongoClient
import bcrypt

client = MongoClient("mongodb://127.0.0.1:27017")
db = client.Cocktail_DB
users = db.users

data = {
    "name": "Calum Kermath",
    "username": "Admin_Calum",
    "password": b"password",  
    "email": "calum@com661.com",
    "favourites": [],
    "is_admin": True  
}


data["password"] = bcrypt.hashpw(data["password"], bcrypt.gensalt())


users.update_one(
    {"username": data["username"]},  
    {"$set": data},                 
    upsert=True                      
)