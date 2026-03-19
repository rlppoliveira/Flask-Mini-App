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

    task = create_task(data)

    return success_response(
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
            "user_id": task.user_id
        },
        201
    )


@task_bp.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = get_tasks()
    data = [
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
            "user_id": task.user_id
        } for task in tasks
    ]
    return success_response(data)
