from pymongo import MongoClient
import bcrypt

client = MongoClient("mongodb://127.0.0.1:27017")
db = client.Cocktail_DB
users = db.users

data = [
    {
    "name": "Bob Jones",
    "username": "Bob_J",
    "password": b"password1",  
    "email": "Bob@com661.com",
    "favourites": [],
    "admin": False  
},
{
    "name": "Calum Kermath",
    "username": "Calum_K",
    "password": b"password2",  
    "email": "Calum@com661.com",
    "favourites": [],
    "admin": False  
},
{
    "name": "Jack Black",
    "username": "Black_J",
    "password": b"password3",  
    "email": "Jack@com661.com",
    "favourites": [],
    "admin": False  
},
{
    "name": "Admin Calum",
    "username": "Admin_Calum",
    "password": b"password4",  
    "email": "Admin@com661.com",
    "favourites": [],
    "admin": True  
}
]

for new_user in data:
    new_user["password"] = bcrypt.hashpw(new_user["password"], bcrypt.gensalt())
    users.insert_one(new_user)
