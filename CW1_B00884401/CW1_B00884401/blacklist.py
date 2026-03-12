from pymongo import MongoClient
import math


client = MongoClient('mongodb://127.0.0.1:27017')  
db = client['Cocktail_DB']  
recipes = db['recipes']  

for recipe in recipes.find():
    update_fields = {}
    for key, value in recipe.items():
        if isinstance(value, float) and math.isnan(value):
            update_fields[key] = None  # Set NaN values to Null
    
    if update_fields:
        recipes.update_one({'_id': recipe['_id']}, {'$set': update_fields})

print("All NaN values have been set to null.")
