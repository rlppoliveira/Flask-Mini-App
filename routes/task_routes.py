from services.task_service import create_task, get_tasks
from utils.responses import success_response, error_response
from flask import Blueprint, request
from database import db
from models.task import Task

# Cria o Blueprint
task_bp = Blueprint("tasks", __name__)

# CREATE TASK
# -------------------------
@task_bp.route("/tasks", methods=["POST"])
def create():
    data = request.get_json()

    if not data:
        return error_response("Invalid JSON data", 400)
    
    if not "title" not in data or not data["title"].strip():
        return error_response("Title is required", 400)

    if "user_id" not in data:
        return error_response("user_id is required", 400)

    task = create_task(data)

    return success_response(task.to_dict(), 201)


# GET ALL TASKS
# -------------------------
@task_bp.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = get_tasks()
    
    return success_response([t.to_dict() for t in tasks])

# UPDATE TASK
# -------------------------
@task_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update(task_id):

    data = request.get_json()

    if not data:
        return error_response("Invalid JSON ", 400)

    task = Task.query.get(task_id)
    
    if not task:
        return error_response("Task not found", 404)
    
    if "title" in data and data["title"].strip():
        return error_response("Title cannot be empty", 400)

    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]
    
    if "completed" in data:
        task.completed = data["completed"]
    
    db.session.commit()

    return success_response(task.to.dict())

# DELETE TASK
# -------------------------
@task_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete(task_id):

    task = Task.query.get(task_id)

    if not task:
        return error_response("task not found", 404)
    
    db.session.delete(task)
    db.session.commit()

    return "", 204
