from models.task import Task
from database import db

def create_task(data):

    task = Task(
        title=data['title'],
        description=data['description'],
        completed= data.get("completed", False),
        user_id=data['user_id']
    )

    db.session.add(task)
    db.session.commit()

    return task

def get_tasks():

    return Task.query.all()
