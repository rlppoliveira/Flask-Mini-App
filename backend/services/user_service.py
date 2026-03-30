from backend.database import db
from backend.models.user import User

def create_user(name):

    user = User(name=name)

    db.session.add(user)
    db.session.commit()

    return user

def get_users():
    return User.query.all()

