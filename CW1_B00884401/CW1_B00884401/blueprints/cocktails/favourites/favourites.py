from flask import Blueprint, make_response, jsonify, request
from decorators import jwt_required, admin_required
from bson import ObjectId
import jwt
import globals

favourites_bp = Blueprint("favourites_bp", __name__)

blacklist = globals.db.blacklist
users = globals.db.users
recipes = globals.db.recipes

user_token = None

@favourites_bp.route("/cocktails/<string:id>/favourites", methods=["POST"])
@jwt_required
def add_favourites(id):
    global user_token
    token = request.headers.get('x-access-token')
    if not token:
        return make_response(jsonify({"message": "Token is missing"}), 401)
    try:
        user_token = jwt.decode(token, globals.secret_key, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        return make_response(jsonify({"message": "Token has expired"}), 401)
    except jwt.InvalidTokenError:
        return make_response(jsonify({"message": "Invalid token"}), 401)
    if 'user_id' not in user_token:
        return make_response(jsonify({"message": "User ID not found in token"}), 401)

    new_favourite = {
        "_id": ObjectId(),
        "cocktailID": id, 
    }
    users.update_one({"_id": ObjectId(user_token["user_id"])},  
        {"$push": {"favourites": new_favourite}})
    return get_favourites()
    

@favourites_bp.route("/favourites", methods=["GET"])
@jwt_required
def get_favourites():
    global user_token
    data_to_return = []
    user = users.find_one({"_id": ObjectId(user_token["user_id"])}, {"favourites": 1, "_id": 0})
    for favourite in user.get("favourites", []):
        favourite_cocktail = recipes.find_one({"_id": ObjectId(favourite["cocktailID"])})  
        if favourite_cocktail is not None:
            favourite_cocktail["favourite_id"] = str(favourite["_id"]) 
            favourite_cocktail["_id"] = str(favourite_cocktail["_id"])  
            if "reviews" in favourite_cocktail:
                for review in favourite_cocktail["reviews"]:
                    review["_id"] = str(review["_id"])
            data_to_return.append(favourite_cocktail)
    print(data_to_return)
    return make_response(jsonify(data_to_return), 200)

@favourites_bp.route("/favourites/<string:id>", methods=["DELETE"])
@jwt_required
def delete_one_favourite(id):
    global user_token
    users.update_one(
        {"_id": ObjectId(user_token["user_id"])},
        {"$pull": {"favourites": {"_id": ObjectId(id)}}}
    )
    return get_favourites()