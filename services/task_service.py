from models.book import Book
from database import db

def create_task(data):

    task = Book(
        title=data['title'],
        description=data['description'],
        completed= data.get("completed", False),
        user_id=data['user_id']
    )

    db.session.add(task)
    db.session.commit()

    return task

def get_tasks():

    return Book.query.all()
