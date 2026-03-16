from services.task_service import create_task, get_tasks
from utils.responses import success_response, error_response
from flask import Blueprint, request


# Cria o Blueprint
task_bp = Blueprint("tasks", __name__)

@task_bp.route("/tasks", methods=["POST"])
def create():
    data = request.get_json()

    if not data or "title" not in data or not data["title"].strip():
        return error_response("Title is required", 400)

    if "user_id" not in data:
        return error_response("user_id is required", 400)

    task, error = create_task(data)

    if error:
        return error_response(error, 404)

    return success_response(
        {
            "id": task.id,
            "title": task.title,
            "description": task.description
        },
        201
    )