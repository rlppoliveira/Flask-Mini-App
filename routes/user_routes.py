from flask import Blueprint, request
from utils.responses import success_response, error_response
from services.user_service import create_user, get_all_users

user_bp = Blueprint("users", __name__)

@user_bp.routes("/users", methods=["POST"])
def create():
    data = request.get_json()

    if not data or "name" not in data or not data["name"].strip():
        return error_response("Name is required", 400)

    user = create_user(data)

    return success_response(user, 201)


@user_bp.routes("/users", methods=["GET"])
def list_users():
    users = get_all_users()
    return success_response(users)