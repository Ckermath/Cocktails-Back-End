import pandas as pd
from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017")
db = client.Cocktail_DB  
users = db.users 
recipes = db.recipes

df = pd.read_csv('all_drinks.csv')
data = df.to_dict(orient="records")

recipes.insert_many(data)
print("Data inserted successfully!")
