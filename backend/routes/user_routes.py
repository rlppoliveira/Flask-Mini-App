from flask import Blueprint, request
from backend.models.book import Book
from backend.utils.responses import success_response, error_response
from backend.services.user_service import create_user, get_users
from backend.models.user import User  
from backend.database import db 

user_bp = Blueprint("users", __name__)



# CREATE USER
# -------------------------
@user_bp.route("/users", methods=["POST"])
def create_user_route():
    data = request.get_json()

    if not data:
        return error_response("Invalid JSON data", 400)

    if "name" not in data or not data["name"].strip():
        return error_response("Name is required", 400)

    user = create_user(data["name"])

    return success_response(user.to_dict(), 201)


# GET ALL USERS
# -------------------------
@user_bp.route("/users", methods=["GET"])
def list_users():

    users = get_users()

    return success_response([user.to_dict() for user in users])


# UPDATE USERS
# -------------------------
@user_bp.route("/user/<int:user_id>", methods=["PUT"])
def upate(user_id):

    data = request.get_json()

    if not data:
        return error_response("Invalid JSON ", 400)
        
    user = User.query.get(user_id)

    if not user:
        return error_response("User not found", 404)
    
    if "name" in data and not data["name"].strip():
        return error_response("Name cannot be empty", 400)
    
    if "name" in data:
        user.name = data["name"]

    db.session.commit()

    return success_response(user.to_dict())


# DELETE USERS
# -------------------------
@user_bp.route("/user/<int:user_id>", methods=["DELETE"])
def delete(user_id):

    user = User.query.get(user_id)

    if not user:
        return error_response("user not found", 404)
    
    db.session.delete(user)
    db.session.commit()

    return "", 204




# GET books BY USER 
# -------------------------
@user_bp.route("/users/<int:user_id>/books", methods=["GET"])
def get_user_books(user_id):

    user = User.query.get(user_id)  # ✔️ funciona perfeitamente

    if not user:
        return error_response("User not found", 404)

    return success_response([book.to_dict() for book in user.books])
