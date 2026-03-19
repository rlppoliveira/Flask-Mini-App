from flask import Blueprint, request
from utils.responses import success_response, error_response
from services.user_service import create_user, get_users
from models.user import User   # ✅ import correto

user_bp = Blueprint("users", __name__)


# -------------------------
# CREATE USER
# -------------------------
@user_bp.route("/users", methods=["POST"])
def create_user_route():
    data = request.get_json()

    if not data or "name" not in data or not data["name"].strip():
        return error_response("Name is required", 400)

    user = create_user(data["name"])

    return success_response({
        "id": user.id,
        "name": user.name
    }, 201)


# -------------------------
# GET ALL USERS
# -------------------------
@user_bp.route("/users", methods=["GET"])
def list_users():

    users = get_users()

    data = [
        {
            "id": user.id,
            "name": user.name
        }
        for user in users
    ]

    return success_response(data)


# -------------------------
# GET TASKS BY USER (ORM 🔥)
# -------------------------
@user_bp.route("/users/<int:user_id>/tasks", methods=["GET"])
def get_user_tasks(user_id):

    # versão moderna (opcional, mas melhor)
    # from database import db
    # user = db.session.get(User, user_id)

    user = User.query.get(user_id)  # ✔️ funciona perfeitamente

    if not user:
        return error_response("User not found", 404)

    data = [
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
        for task in user.tasks
    ]

    return success_response(data)