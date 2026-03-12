from flask import Blueprint, request, make_response, jsonify
from decorators import jwt_required, admin_required
import globals
from bson import ObjectId

reviews_bp = Blueprint("reviews_bp", __name__)

recipes = globals.db.recipes

@reviews_bp.route("/cocktails/<string:id>/reviews", methods=["POST"])
@jwt_required
def add_review(id):
    create_review = {
        "_id": ObjectId(),
        "name": request.form["name"],
        "review": request.form["review"],
        "rating": request.form["rating"]
    }
    recipes.update_one(
        {"_id": ObjectId(id)},
        {"$push": {"reviews": create_review}}
    )
    new_review_link = "http://localhost:5000/cocktails/" + id + "/reviews/" + str(create_review['_id'])
    return make_response(jsonify({"url": new_review_link}), 201)

@reviews_bp.route("/cocktails/<string:id>/reviews/<string:review_id>", methods=["DELETE"])
@jwt_required
@admin_required
def delete_one_review(id, review_id):
    recipes.update_one(
        {"_id": ObjectId(id)},
        {"$pull": {"reviews": {"_id": ObjectId(review_id)}}}
    )
    return make_response(jsonify({}),200)

@reviews_bp.route("/cocktails/<string:id>/reviews", methods=["GET"])
def get_all_reviews(id):
    data_to_return = []
    cocktail = recipes.find_one({"_id": ObjectId(id)}, {"reviews": 1, "_id": 0})
    
    for reviews in cocktail["reviews"]:
        reviews["_id"] = str(reviews["_id"])
        data_to_return.append(reviews)
    
    return make_response(jsonify(data_to_return), 200)

@reviews_bp.route("/cocktails/<string:id>/reviews/<string:review_id>", methods=["PUT"])
@jwt_required
def edit_review(id, review_id):
    edited_review = {
        "reviews.$.name": request.form["editname"],
        "reviews.$.review": request.form["editreview"],
        "reviews.$.rating": request.form["editrating"]
    }

    recipes.update_one({"reviews._id": ObjectId(review_id)}, {"$set": edited_review})

    print(edited_review) 

    edit_event_url = f"http://127.0.0.1:5000/cocktails/{id}/reviews/{review_id}"

    return make_response(jsonify({"url": edit_event_url, "edited_review": edited_review}), 200)
