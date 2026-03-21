from database import db
from datetime import datetime

class Book(db.Model):

    __tablename__ = "books"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(500))
    available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    borrows = db.relationship("Borrow", backref="book", lazy=True)
    reviews = db.relationship("Review", backref="book", lazy=True)

def to_dict(self):
    return {
        "id": self.id,
        "title": self.title,
        "author": self.author,
        "description": self.description,
        "available": self.available
    }