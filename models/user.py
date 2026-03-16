#sqalchemy database model for user
from database import db

class User(db.Model):
    _tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)

    tasks = db.relationship("Task", backref="user", lazy=True)

    