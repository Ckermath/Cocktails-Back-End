from flask import Blueprint, request, make_response, jsonify
from decorators import jwt_required, admin_required
import globals
from bson import ObjectId

cocktails_bp = Blueprint("cocktails_bp", __name__)

recipes = globals.db.recipes 

@cocktails_bp.route("/cocktails", methods=["GET"])
def show_all_cocktails():
    page_num, page_size = 1, 10
    if request.args.get('pn'):
        page_num = int(request.args.get('pn'))
    if request.args.get('ps'):
        page_size = int(request.args.get('ps'))
    page_start = page_size * (page_num - 1)
    
    data_to_return = []
    for cocktail in recipes.find().skip(page_start).limit(page_size):
        cocktail['_id'] = str(cocktail['_id'])
        data_to_return.append(cocktail)
    return make_response(jsonify({"data": data_to_return}), 200)

@cocktails_bp.route("/cocktails/<string:id>", methods=["GET"])
def show_one_cocktail(id):
    cocktail = recipes.find_one({'_id': ObjectId(id)})
    
    if cocktail is not None:
        cocktail['_id'] = str(cocktail['_id'])
        if 'reviews' in cocktail:
            for review in cocktail['reviews']:
                review['_id'] = str(review['_id'])
            return make_response(jsonify(cocktail), 200)
    else:
        return make_response(jsonify({"error": "Invalid Cocktail ID"}), 404)

@cocktails_bp.route("/cocktails", methods=["POST"])
def add_cocktail():
    required_fields = ["strDrink", "strAlcoholic", "strCategory", "strDrinkThumb", "strGlass"]

    for field in required_fields:
        if field not in request.form:
            return make_response(jsonify({"error": f"Missing field: {field}"}), 400)

    if "strDrink" in request.form and \
       "strAlcoholic" in request.form and \
       "strCategory" in request.form and \
       "strDrinkThumb" in request.form and \
       "strGlass" in request.form:
        
        new_cocktail = {
            "strDrink": request.form.get("strDrink"),  
            "dateModified": request.form.get("dateModified", None),
            "idDrink": request.form.get("idDrink", None),
            "strAlcoholic": request.form.get("strAlcoholic"),
            "strCategory": request.form.get("strCategory"), 
            "strDrinkThumb": request.form.get("strDrinkThumb"),  
            "strGlass": request.form.get("strGlass"),  
            "strIBA": request.form.get("strIBA", None),
            "strIngredient1": request.form.get("strIngredient1", None),  
            "strIngredient2": request.form.get("strIngredient2", None), 
            "strIngredient3": request.form.get("strIngredient3", None), 
            "strIngredient4": request.form.get("strIngredient4", None),
            "strIngredient5": request.form.get("strIngredient5", None), 
            "strIngredient6": request.form.get("strIngredient6", None),  
            "strIngredient7": request.form.get("strIngredient7", None),  
            "strIngredient8": request.form.get("strIngredient8", None), 
            "strIngredient9": request.form.get("strIngredient9", None),  
            "strIngredient10": request.form.get("strIngredient10", None),  
            "strIngredient11": request.form.get("strIngredient11", None),  
            "strIngredient12": request.form.get("strIngredient12", None),
            "strIngredient13": request.form.get("strIngredient13", None),  
            "strIngredient14": request.form.get("strIngredient14", None),  
            "strIngredient15": request.form.get("strIngredient15", None),
            "strInstructions": request.form.get("strInstructions", None), 
            "strMeasure1": request.form.get("strMeasure1", None),  
            "strMeasure2": request.form.get("strMeasure2", None), 
            "strMeasure3": request.form.get("strMeasure3", None),
            "strMeasure4": request.form.get("strMeasure4", None), 
            "strMeasure5": request.form.get("strMeasure5", None),  
            "strMeasure6": request.form.get("strMeasure6", None), 
            "strMeasure7": request.form.get("strMeasure7", None), 
            "strMeasure8": request.form.get("strMeasure8", None),  
            "strMeasure9": request.form.get("strMeasure9", None),
            "strMeasure10": request.form.get("strMeasure10", None),  
            "strMeasure11": request.form.get("strMeasure11", None),  
            "strMeasure12": request.form.get("strMeasure12", None),  
            "strMeasure13": request.form.get("strMeasure13", None),  
            "strMeasure14": request.form.get("strMeasure14", None),  
            "strMeasure15": request.form.get("strMeasure15", None),  
            "strVideo": request.form.get("strVideo", None),  
            "reviews": []  
        }
        
        new_cocktail_id = recipes.insert_one(new_cocktail)
        new_cocktail_link = "http://localhost:5000/cocktails/" + str(new_cocktail_id.inserted_id)
        
        return make_response(jsonify({"url": new_cocktail_link}), 201)

@cocktails_bp.route("/cocktails/<string:id>", methods=["PUT"])
def edit_cocktail(id):
    if "strDrink" in request.form and "strAlcoholic" in request.form and \
       "strCategory" in request.form and "strDrinkThumb" in request.form and \
       "strGlass" in request.form:
        
        result = recipes.update_one(
            {"_id": ObjectId(id)},
            {
                "$set": {
                    "strDrink": request.form["strDrink"],
                    "strAlcoholic": request.form["strAlcoholic"],
                    "strCategory": request.form["strCategory"],
                    "strDrinkThumb": request.form["strDrinkThumb"],
                    "strGlass": request.form["strGlass"],
                    "strInstructions": request.form.get("strInstructions", None),
                    "strIngredient1": request.form.get("strIngredient1", None),
                    "strIngredient2": request.form.get("strIngredient2", None),
                    "strIngredient3": request.form.get("strIngredient3", None), 
                    "strIngredient4": request.form.get("strIngredient4", None),
                    "strIngredient5": request.form.get("strIngredient5", None), 
                    "strIngredient6": request.form.get("strIngredient6", None),  
                    "strIngredient7": request.form.get("strIngredient7", None),  
                    "strIngredient8": request.form.get("strIngredient8", None), 
                    "strIngredient9": request.form.get("strIngredient9", None),  
                    "strIngredient10": request.form.get("strIngredient10", None),  
                    "strIngredient11": request.form.get("strIngredient11", None),  
                    "strIngredient12": request.form.get("strIngredient12", None),
                    "strIngredient13": request.form.get("strIngredient13", None),  
                    "strIngredient14": request.form.get("strIngredient14", None),  
                    "strIngredient15": request.form.get("strIngredient15", None),
                    "strMeasure1": request.form.get("strMeasure1", None),
                    "strMeasure2": request.form.get("strMeasure2", None),
                    "strMeasure3": request.form.get("strMeasure3", None),
                    "strMeasure4": request.form.get("strMeasure4", None), 
                    "strMeasure5": request.form.get("strMeasure5", None),  
                    "strMeasure6": request.form.get("strMeasure6", None), 
                    "strMeasure7": request.form.get("strMeasure7", None), 
                    "strMeasure8": request.form.get("strMeasure8", None),  
                    "strMeasure9": request.form.get("strMeasure9", None),
                    "strMeasure10": request.form.get("strMeasure10", None),  
                    "strMeasure11": request.form.get("strMeasure11", None),  
                    "strMeasure12": request.form.get("strMeasure12", None),  
                    "strMeasure13": request.form.get("strMeasure13", None),  
                    "strMeasure14": request.form.get("strMeasure14", None),  
                    "strMeasure15": request.form.get("strMeasure15", None),  
                    "strVideo": request.form.get("strVideo", None),  
                    "reviews": []  
                }
            }
        )
        
        if result.matched_count == 1:
            edited_cocktail_link = "http://localhost:5000/api/v1.0/cocktails/" + id
            return make_response(jsonify({"url": edited_cocktail_link}), 200)
        else:
            return make_response(jsonify({"error": "Invalid cocktail ID"}), 404)
    else:
        return make_response(jsonify({"error": "Missing form data"}), 400)
    
@cocktails_bp.route("/cocktails/search", methods=["GET"])
def search_cocktails():
    name_query = request.args.get("strDrink")
    alcoholic_query = request.args.get("strAlcoholic")
    category_query = request.args.get("strCategory")
    query = {}

    if name_query:
        query["strDrink"] = {"$regex": name_query, "$options": "i"}
    if alcoholic_query:
        query["strAlcoholic"] = {"$regex": alcoholic_query, "$options": "i"}
    if category_query:
        query["strCategory"] = {"$regex": category_query, "$options": "i"}
    
    cocktails = list(recipes.find(query))
    for cocktail in cocktails:
        cocktail["_id"] = str(cocktail["_id"])
    return jsonify(cocktails), 200


@cocktails_bp.route("/cocktails/<string:id>", methods=["DELETE"])
@jwt_required
@admin_required
def delete_cocktail(id):
    try:
        result = recipes.delete_one({"_id": ObjectId(id)})
        
        if result.deleted_count == 1:
            return make_response(jsonify({"message": "Deleted"}), 204)
        else:
            return make_response(jsonify({"error": "Invalid cocktail ID"}), 404)
    except Exception as e:
        return make_response(jsonify({"error": "Invalid cocktail ID or a server error has occured"}), 400)

@cocktails_bp.route("/cocktails/search/ingredients", methods=["GET"])
def search_ingredients():
    search = request.args.get("ingredient")
    query = {}

    if search:
        query["$or"] = [
            {"strIngredient1": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient2": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient3": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient4": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient5": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient6": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient7": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient8": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient9": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient10": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient11": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient12": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient13": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient14": {"$regex": search, "$options": "i", "$ne": None}},
            {"strIngredient15": {"$regex": search, "$options": "i", "$ne": None}},
        ]
    else:
        return jsonify({"message": "No ingredient provided for search."}), 400
    
    cocktails = list(recipes.find(query))
    
    if not cocktails:
        return jsonify({"message": "No cocktails found with that ingredient."}), 404

    for cocktail in cocktails:
        cocktail["_id"] = str(cocktail["_id"])
    
    return jsonify(cocktails), 200