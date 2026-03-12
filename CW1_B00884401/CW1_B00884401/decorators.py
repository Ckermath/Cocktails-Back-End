from flask import request, jsonify, make_response
from pymongo import MongoClient
from bson import ObjectId
from flask_cors import CORS
from functools import wraps
import jwt
import datetime
import functools
import bcrypt
from uuid import uuid4
import requests
from bs4 import BeautifulSoup
import math
import globals


blacklist = globals.db.Blacklist


def jwt_required(func):
    @wraps(func)
    def jwt_required_wrapper(*args, **kwargs):
        token = None
        if 'x-access-token' in request.headers:
            token = request.headers['x-access-token']
        if not token:
            return make_response(jsonify({'message': 'Token is missing'}), 401)
        try:
            user_token = jwt.decode(token, globals.secret_key , algorithms="HS256")
        except:
            return make_response(jsonify({'message': 'Token is invalid'}), 401)
        blacklist_token = blacklist.find_one({"token": token})
        if blacklist_token is not None:
            return make_response(jsonify({"message": "Token has been cancelled"}), 401)
        return func(*args, **kwargs)
    return jwt_required_wrapper

def admin_required(func):
    @wraps(func)
    def admin_required_wrapper(*args, **kwargs):
        token= request.headers['x-access-token']
        data = jwt.decode(token, globals.secret_key, algorithms='HS256')
        if data['admin']:
            return func(*args, **kwargs)
        else:
            return make_response(jsonify({'message' : 'Admin required'}), 401)
    return admin_required_wrapper
