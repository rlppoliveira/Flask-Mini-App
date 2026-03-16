from flask import Blueprint, request
from utils.responses import success_response, error_response
from services.user_service import create_user, get_users

user_bp = Blueprint("users", __name__)

@user_bp.route("/users", methods=["POST"])
def create():
    data = request.get_json()

    if not data or "name" not in data or not data["name"].strip():
        return error_response("Name is required", 400)

    user = create_user(data["name"])

    return success_response({
        "id": user.id,
        "name": user.name
    }, 201)


@user_bp.route("/users", methods=["GET"])
def list_users():

    users = get_users()
    data = [
        {
            "id": user.id,
            "name": user.name
        } for user in users
    ]
    return success_response(data)
