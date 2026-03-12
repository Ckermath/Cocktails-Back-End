from flask import Blueprint, request, jsonify, make_response
import globals
from decorators import jwt_required, admin_required
import bcrypt
import jwt
import datetime

auth_bp = Blueprint("auth_bp", __name__)

blacklist = globals.db.blacklist
users = globals.db.users

@auth_bp.route('/login', methods=['GET'])
def login():
    auth = request.authorization
    if auth:
        user = users.find_one({'username': auth.username})
        if user is not None:
            if bcrypt.checkpw(bytes(auth.password, 'UTF-8'), user["password"]):
                token = jwt.encode({
                    'user': auth.username,
                    'admin':user['admin'],
                    'user_id': str(user["_id"]),
                    'exp': datetime.datetime.now(datetime.UTC) + datetime.timedelta(minutes=30),
                }, globals.secret_key, algorithm="HS256")
                
                return make_response(jsonify({
                    'token': token
                }), 200)
            else:
                return make_response(jsonify({'message': 'Bad password'}), 401)
        else:
            return make_response(jsonify({'message': 'Bad username'}), 401)
    return make_response(jsonify({'message': 'Authentication required'}), 401)

@auth_bp.route('/register', methods=["POST"])
def register():
    data = request.form
    if "name" in data and "username" in data and "email" in data and "password" in data:
        new_user = {
            "name": data["name"],
            "username": data["username"],
            "email": data["email"],
            "password": data["password"].encode('utf-8'), 
            "favourites": []
        }
        new_user["password"] = bcrypt.hashpw(new_user["password"], bcrypt.gensalt())
        users.insert_one(new_user)
        return make_response(jsonify({"message": "Success"}), 201)
    else:
        return make_response(jsonify({"error": "Missing form data"}), 400)

@auth_bp.route('/logout', methods=["GET"])
@jwt_required
def logout():
    if 'x-access-token' in request.headers:
        token = request.headers['x-access-token']
    if not token:
        return make_response(jsonify({"message": "Token is missing"}), 401)
    else:
        blacklist.insert_one({"token": token})
        return make_response(jsonify({"message": "Logout successful"}), 200)
